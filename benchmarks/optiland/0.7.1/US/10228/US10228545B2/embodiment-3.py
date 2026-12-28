"""US10228545B2/embodiment-3: camera lens, 6 elements, 13.476 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 13.476 / 1.6
HALF_FIELD = 20.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -2.022, None),  # 1: stop
    (5.023438231, 2.77, (1.565, 58)),
    (18.82597774, 0.05, None),
    (5.574455274, 1.067, (1.565, 58)),
    (9.624741343, 0.096, None),  # 5
    (9.230203988, 0.394, (1.661, 20.4)),
    (3.970267553, 1.353, None),
    (4.28472018, 0.362, (1.565, 54.5)),
    (3.692581429, 2.278, None),
    (-3.862435713, 0.614, (1.661, 20.4)),  # 10
    (-3.264217886, 0.625, None),
    (14.48522736, 1.486, (1.65, 21.4)),
    (8.713405664, 0.5, None),
    (INF, 0.2, (1.517, 64.13)),
    (INF, 2.204, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1804347, 2.336907e-05, -1.121223e-05, 7.045784e-07, -7.420669e-08),
    3: (-44.96778, -6.746122e-04, -3.08326e-06, 1.128476e-06, -2.426926e-08),
    4: (-0.3248381, -1.068436e-03, 5.815113e-06, -2.542703e-06, 5.466436e-07),
    5: (-2.698201, -6.123438e-04, 3.677497e-05, 6.462691e-06, -3.825838e-07),
    6: (-8.116769, -4.06171e-04, 2.322692e-05, 3.773397e-06, -1.044259e-07),
    7: (0.7334189, -1.751372e-03, -4.669641e-05, -2.349425e-05, 1.191944e-06),
    8: (-4.115281, -1.0228e-02, -1.711629e-04, 4.101813e-05, -2.185021e-06),
    9: (-3.155896, -1.073018e-02, -9.861801e-05, 3.298969e-05, -2.955185e-06),
    10: (-0.5062143, -1.202346e-03, -1.936499e-04, -3.428454e-05, -1.734224e-06),
    11: (-0.3395803, 4.813195e-03, -1.510782e-04, -1.534602e-05, 2.105333e-06),
    12: (-21.274533, 3.62163e-04, 1.66184e-05, -4.33122e-07, -1.71745e-08),
    13: (-30.55616, -1.823735e-03, 5.133584e-05, -4.665563e-07, -2.484068e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10228545B2/embodiment-3")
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
