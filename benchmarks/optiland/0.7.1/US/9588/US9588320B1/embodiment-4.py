"""US9588320B1/embodiment-4: wide-angle lens, 6 elements, 3.458 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.458 / 1.6
HALF_FIELD = 70.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.82143808, 0.854, (1.497, 81.61)),  # 1
    (4.526040094, 1.933, None),
    (6.048242554, 0.696, (1.565, 58)),
    (2.604224743, 3.998, None),
    (24.02357352, 3.274, (2.003, 19.32)),  # 5
    (15.89590754, 0.684, None),
    (INF, -0.454, None),  # 7: stop
    (9.770584895, 1.611, (1.565, 58)),
    (-6.260698691, 0.833, None),
    (7.867856365, 5.055, (1.565, 58)),  # 10
    (-4.826558934, 0.076, None),
    (-4.233384205, 0.965, (1.65, 21.4)),
    (-10.84267962, 0.5, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 4.126, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-2.895753, -6.872493e-04, -5.713381e-05, -4.922138e-07, 4.37928e-08),
    4: (-0.5305419, -5.196963e-04, -9.126514e-05, 7.401893e-06, -1.324272e-06),
    8: (1.287252, 4.118629e-04, -1.136292e-05, -2.276806e-06, 9.598033e-08),
    9: (-0.07238133, 8.346616e-05, 3.769059e-06, -9.982125e-07, 7.40288e-08),
    10: (-1.102549, -3.694356e-04, -6.297694e-05, 2.259523e-06, -4.631574e-07),
    11: (-0.03507269, -3.892551e-04, 4.799095e-05, 8.167494e-06, -3.644669e-07),
    12: (0.08157804, 2.276216e-03, 1.211605e-04, -4.236754e-07, 3.715526e-07),
    13: (-16.79229, 1.527674e-03, 6.710888e-05, -4.237391e-06, 4.259586e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9588320B1/embodiment-4")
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
