"""US9442275B2/embodiment-5: wide-angle lens, 6 elements, 3.842 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.842 / 2
HALF_FIELD = 45.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.26295, None),  # 1: stop
    (2.01931, 0.317102, (1.55, 56.5)),
    (3.79637, 0.245046, None),
    (4.49227, 0.339076, (1.565, 58)),
    (6.78379, 0.253031, None),  # 5
    (-7.30029, 0.2, (1.65, 21.4)),
    (-11.3279, 0.05, None),
    (3.6091, 0.319568, (1.565, 58)),
    (3.94566, 0.233369, None),
    (-6.76408, 1.713261, (1.565, 58)),  # 10
    (-1.03668, 0.05, None),
    (-168.766, 0.880727, (1.583, 30.2)),
    (1.13569, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.471979, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.49675, -1.26891e-02, 7.51885e-03, -1.08733e-02, 6.20743e-03, 0.0, 0.0),
    3: (8.845484, -1.84995e-02, 4.67945e-03, -1.69093e-03, 2.45638e-03, 0.0, 0.0),
    4: (-32.22723, -5.26836e-03, -1.65236e-02, -3.54862e-04, 3.11203e-03, 0.0, 0.0),
    5: (33.553729, -8.69449e-02, -1.78191e-02, -1.67474e-02, 6.63913e-03, 0.0, 0.0),
    6: (-50.0, -1.29953e-02, -4.60947e-02, -8.0625e-03, 3.78945e-03, 0.0, 0.0),
    7: (15.257078, 2.73454e-02, 1.36909e-02, -1.38508e-02, 3.88053e-03, 0.0, 0.0),
    8: (-30.418957, -2.51111e-02, -1.76745e-02, 1.97043e-02, -9.08503e-03, 0.0, 0.0),
    9: (-15.8966, -2.11592e-02, -2.13423e-02, 8.6675e-03, -2.75244e-03, 0.0, 0.0),
    10: (-50.0, -6.0418e-03, 8.62126e-03, -1.9341e-02, 2.43783e-03, 3.01156e-03, -6.9509e-04),
    11: (-3.238257, -4.13531e-02, 3.88102e-04, -9.71616e-05, -1.14095e-04, -8.37633e-05, 3.79482e-05),
    12: (50.0, -2.10233e-02, -1.08215e-02, 5.6033e-05, 4.67198e-04, 9.45332e-05, -3.47178e-05),
    13: (-6.001459, -1.47349e-02, 3.19715e-04, 3.4365e-05, -4.71066e-06, -7.13396e-08, 3.44204e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9442275B2/embodiment-5")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
