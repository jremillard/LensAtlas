"""Wide-angle lens, 4 elements, 1.422 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.646364

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-48.119, 1.0711, -2.8963, 9.3786, -21.92, 29.827, -9.3618, -31.826, 43.983, -17.956),
    3: (9.7071, 1.5499, 18.548, -641.43, 11215.0, -115350.0, 725650.0, -2730400.0, 5643000.0, -4912300.0),
    5: (28.298, 0.23988, -10.528, 296.15, -5002.3, 52172.0, -341160.0, 1355400.0, -2984700.0, 2774700.0),
    6: (27.864, -2.0034, 6.3955, -15.411, 3.0312, 132.51, -482.03, 835.27, -748.76, 282.17),
    7: (-7.2519, -0.35664, 1.4907, -4.972, 11.006, -16.94, 18.976, -15.167, 7.5404, -1.6703),
    8: (-1.243, 0.98594, -4.4503, 11.621, -19.838, 20.879, -11.394, 1.3257, 1.3804, -0.43724),
    9: (-17.001, -0.13612, -4.0459, 13.375, -28.815, 44.466, -44.57, 26.767, -8.6867, 1.1686),
    10: (-2.9385, -0.87056, 1.2393, -1.3197, 0.96162, -0.37044, 0.018284, 0.03888, -0.013016, 0.0013142),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.668, None),  # 1
    (-4.759, 0.32, 1.5444),
    (2.372, 0.348, None),
    (INF, -0.02, None),  # 4: stop
    (2.64, 1.028, 1.5444),  # 5
    (5.273, 0.069, None),
    (0.852, 1.049, 1.5444),
    (-1.04, 0.03, None),
    (1.594, 0.325, 1.67),
    (0.591, 0.3, None),  # 10
    (INF, 0.21, 1.5168),
    (INF, 0.367, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11644645B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=57.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
