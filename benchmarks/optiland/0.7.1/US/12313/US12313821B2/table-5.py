"""Camera lens, 6 elements, 11.695 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 4.87221

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.00077775, -0.00076229, 0.00085745, -0.00055542, 0.00020217, -4.3318e-05, 5.2903e-06, -3.3181e-07, 7.4062e-09),
    2: (0.0, -0.030837, 0.026168, -0.016239, 0.0073156, -0.0022242, 0.00043177, -5.0646e-05, 3.2436e-06, -8.6424e-08),
    3: (0.0, -0.004972, 0.029577, -0.025261, 0.011927, -0.0032761, 0.00048621, -2.6722e-05, -1.5502e-06, 1.8942e-07),
    4: (0.0, 0.02454, 0.018011, -0.02848, 0.021555, -0.011561, 0.0046093, -0.0012568, 0.00020139, -1.4044e-05),
    5: (0.0, -0.071775, 0.030009, -0.013874, -0.02192, 0.032451, -0.018031, 0.0051932, -0.00077463, 4.7459e-05),
    6: (0.0, -0.13087, 0.051248, 0.016108, -0.04734, 0.038062, -0.016639, 0.0042281, -0.00058849, 3.4805e-05),
    7: (0.0, -0.047573, 0.024783, 0.06902, -0.088645, 0.051323, -0.01733, 0.003509, -0.00039304, 1.8485e-05),
    8: (0.0, 0.0059768, 0.024952, -6.5957e-05, -0.014352, 0.0095323, -0.0027668, 0.00031234, 1.784e-05, -5.2113e-06),
    9: (0.0, -0.0074208, 0.020765, -0.023968, 0.018627, -0.01116, 0.0043379, -0.0010057, 0.00011588, -4.0102e-06),
    10: (0.0, -0.064596, 0.079102, -0.062716, 0.035799, -0.014686, 0.0040956, -0.00073338, 7.5836e-05, -3.4173e-06),
    11: (0.0, -0.17516, 0.10203, -0.050571, 0.018804, -0.0050196, 0.00091638, -0.00010809, 7.4427e-06, -2.2746e-07),
    12: (0.0, -0.12187, 0.05318, -0.021236, 0.0063406, -0.0013513, 0.00019529, -1.7993e-05, 9.4322e-07, -2.1127e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.81234, 1.808, 1.5444),  # 1
    (13.71873, 0.093, None),
    (-43.88017, 0.35, 1.6359),
    (7.86986, 0.634, None),
    (4.04515, 0.292, 1.6501),  # 5
    (3.5474, 0.132, None),
    (16.28474, 0.424, 1.6152),
    (29.88025, 0.949, None),
    (-4.14052, 0.649, 1.67),
    (-4.69071, 0.346, None),  # 10
    (3.59453, 0.483, 1.5444),
    (3.2121, 0.3, None),
    (INF, 0.21, 1.5168),
    (INF, 4.431, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12313821B2/table-5")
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
lens = build(ROWS, angle=23.27)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
