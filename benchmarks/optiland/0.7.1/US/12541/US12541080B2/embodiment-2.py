"""US12541080B2/embodiment-2: telephoto lens, 4 elements, 17.66 mm, f/3.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 17.66 / 3.37

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.762, None),  # 1: stop
    (4.4146, 1.714, (1.534, 56)),
    (-38.0958, 0.514, None),
    (-3.009, 1.294, (1.587, 28.3)),
    (-19.3258, 0.804, None),  # 5
    (2.8399, 1.072, (1.587, 28.3)),
    (3.1598, 0.347, None),
    (INF, 0.371, None),
    (-33.3333, 0.65, (1.548, 45.9)),
    (-13.4496, 6.411, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 5.017, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.356974, 1.0656493e-03, -2.4086945e-04, 1.7597146e-05, -2.5308376e-06, -5.238916e-08, -2.9886803e-08, 0.0),
    3: (-30.3969, 1.3028567e-02, -4.3583951e-03, 9.9364412e-04, -1.4095635e-04, 9.0720693e-06, -2.9601878e-07, 1.1376699e-08),
    4: (-9.12102, 8.3380053e-03, -3.4256944e-03, 1.3550067e-03, -3.3035245e-04, 4.8873407e-05, -4.1260873e-06, 1.5294327e-07),
    5: (42.3414, 6.3759382e-03, -2.2812547e-03, 1.2971755e-03, -4.3296609e-04, 8.0242745e-05, -7.5634725e-06, 2.8411346e-07),
    6: (-6.84043, -3.3027726e-03, -5.4211141e-03, 3.4978568e-03, -1.1968194e-03, 2.1108356e-04, -1.7468305e-05, 4.8307769e-07),
    7: (-8.83354, -1.1826955e-02, -5.0250207e-04, 2.4947555e-03, -1.1095697e-03, 2.0165019e-04, -1.3593848e-05, 1.2948307e-07),
    9: (-99.0, -2.7491446e-02, 4.5462541e-03, 4.7934039e-04, -4.4508832e-04, 4.2239542e-05, 8.6220765e-06, -1.2790651e-06),
    10: (-10.8878, -1.358941e-02, 1.9444487e-03, 2.8956046e-04, -3.3410812e-04, 8.3783089e-05, -9.0093211e-06, 3.2374979e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12541080B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
