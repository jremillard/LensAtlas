"""US11262547B2/embodiment-2: miniature camera lens, 7 elements, 4.941 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.941 / 2
HALF_FIELD = 38.465

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.203, None),  # 1: stop
    (2.387, 0.411, (1.5444, 55.82)),
    (4.028, 0.055, None),
    (3.118, 0.428, (1.5444, 55.82)),
    (8.832, 0.321, None),  # 5
    (-32.106, 0.619, (1.8211, 24.06)),
    (21.793, 0.108, None),
    (83.358, 0.465, (1.661, 20.53)),
    (46.334, 0.428, None),
    (4.907, 0.396, (1.6359, 23.82)),  # 10
    (2.501, 0.062, None),
    (2.2, 0.48, (1.5444, 55.82)),
    (3.903, 0.13, None),
    (2.033, 1.02, (1.5346, 55.69)),
    (1.663, 0.535, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.558, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.070359, -2.5845e-02, -3.5086e-03, -1.1259e-02, -7.5732e-04, 1.3174e-03, 1.7624e-03, -8.6374e-04),
    3: (-64.561, -6.1365e-02, 3.0544e-02, -1.5205e-02, 8.0015e-03, -1.1119e-03, 3.7671e-04, -5.6885e-04),
    4: (2.6918, -1.3704e-01, 8.0334e-02, -2.3629e-02, 1.0635e-02, -6.3754e-03, 3.2238e-03, -1.6473e-03),
    5: (-82.427, -6.3298e-02, -1.1056e-02, 5.766e-02, -9.1561e-02, 7.6259e-02, -3.1781e-02, 4.9459e-03),
    6: (-38.623, -1.0295e-01, 9.2422e-02, -1.489e-01, 1.818e-01, -1.1741e-01, 3.8976e-02, -5.1391e-03),
    7: (-1702.9, -1.2315e-01, 1.1942e-01, -1.7919e-01, 1.8103e-01, -1.0234e-01, 2.8522e-02, -3.1594e-03),
    8: (-566.96, -1.3164e-01, 1.067e-01, -1.0791e-01, 5.2711e-02, -1.3689e-02, 1.1833e-03, -3.3614e-04),
    9: (422.74, -4.3333e-02, 4.3531e-02, -3.4181e-02, 1.2186e-02, 8.6023e-04, -1.6844e-03, 3.8619e-04),
    10: (-380.01, 7.4242e-03, -1.6565e-02, 3.8214e-02, -4.1812e-02, 1.8871e-02, -3.9099e-03, 2.7968e-04),
    11: (-14.576, -9.7239e-02, 5.6321e-02, 1.5669e-02, -3.26e-02, 1.4302e-02, -2.7023e-03, 1.9137e-04),
    12: (-4.9899, 1.2291e-02, -1.0193e-01, 9.0774e-02, -4.1335e-02, 9.7973e-03, -1.1598e-03, 5.5262e-05),
    13: (-163.92, 7.0837e-02, -1.2632e-01, 7.5907e-02, -2.528e-02, 4.7331e-03, -4.5835e-04, 1.7741e-05),
    14: (-8.4647, -1.5118e-01, 4.7477e-02, -5.0419e-03, -1.8751e-04, 8.7072e-05, -6.983e-06, 1.797e-07),
    15: (-2.8521, -9.1532e-02, 3.5452e-02, -8.2841e-03, 1.1635e-03, -9.671e-05, 4.4061e-06, -8.534e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11262547B2/embodiment-2")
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
