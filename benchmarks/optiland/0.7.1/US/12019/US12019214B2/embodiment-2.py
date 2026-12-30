"""Miniature camera lens, 8 elements, f/1.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.45  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.19336, 0.00083905, -0.00035075, 0.0015309, -0.0014704, 0.0006996, -0.00019095, 3.0158e-05, -2.5613e-06, 9.0539e-08),
    2: (2.8675, -0.04617, 0.037896, -0.0016651, -0.018484, 0.01399, -0.0050228, 0.00098886, -0.00010246, 4.3669e-06),
    3: (-9.9952, -0.02394, -0.012185, 0.048607, -0.046248, 0.02355, -0.0071164, 0.001274, -0.00012466, 5.1296e-06),
    4: (-7.3008, 0.070148, -0.098098, 0.035781, 0.023477, -0.026541, 0.010625, -0.0021944, 0.00023323, -1.0109e-05),
    5: (2.5889, 0.070856, -0.077928, -0.0041514, 0.057721, -0.043637, 0.015832, -0.0031492, 0.00033031, -1.4332e-05),
    6: (9.7029, 0.0035965, -0.0050705, 0.0048035, 0.0018614, -0.0039335, 0.0019789, -0.00047107, 5.4749e-05, -2.491e-06),
    7: (-17.42, -0.013254, -0.0088105, 0.016766, -0.0091037, 0.0012737, 0.00058561, -0.00027204, 4.2354e-05, -2.3562e-06),
    8: (-12.808, -0.02522, 0.0018636, 0.010615, -0.009427, 0.0037996, -0.00082692, 8.8281e-05, -2.3972e-06, -1.7544e-07),
    9: (-9.2892, -0.024151, 0.0054971, 0.0018435, -0.0015768, 0.00040569, -5.573e-05, 2.5472e-06, 2.3254e-08, 0.0),
    10: (-0.72, -0.023956, 0.0042795, 0.0018328, -0.0017316, 0.00064011, -0.00016688, 2.8307e-05, -2.8576e-06, 1.3934e-07),
    11: (8.363, -0.0086349, -0.011804, 0.0095644, -0.008111, 0.0046476, -0.0017571, 0.00040334, -5.1519e-05, 2.9072e-06),
    12: (-1.3205, -0.0071953, -0.010735, 0.010456, -0.0071599, 0.0032421, -0.0009562, 0.00017275, -1.7046e-05, 7.0394e-07),
    13: (-3.1069, -0.057983, -0.0079498, 0.01341, -0.0081765, 0.0031393, -0.00077048, 0.00011374, -9.0959e-06, 3.0536e-07),
    14: (-6.6805, -0.045064, -0.0020427, 0.0061499, -0.0032003, 0.00097673, -0.00018487, 2.0998e-05, -1.3012e-06, 3.3813e-08),
    15: (0.42663, -0.018486, 0.001489, -0.00027652, 0.00018831, -3.1445e-05, 4.2563e-07, 3.1559e-07, -2.7526e-08, 7.061e-10),
    16: (-30.0, -0.026567, 0.0028881, -0.00030504, 9.8923e-05, -1.8235e-05, 1.1997e-06, 2.4247e-08, -6.6001e-09, 2.2975e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.158, 0.899, 1.5444),  # 1
    (4.874, 0.064, None),
    (3.343, 0.304, 1.68),
    (2.628, 0.09, None),
    (4.398, 1.013, 1.5444),  # 5
    (18.63, 0.153, None),
    (4.07, 0.32, 1.68),
    (4.173, 0.772, None),
    (11.764, 0.38, 1.68),
    (10.993, 1.003, None),  # 10
    (-20.051, 0.5, 1.68),
    (-14.726, 0.431, None),
    (6.983, 0.5, 1.5444),
    (4.368, 1.188, None),
    (-6.853, 0.514, 1.5444),  # 15
    (-182.146, 0.4, None),
    (INF, 0.21, 1.5168),
    (INF, 0.399, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12019214B2/embodiment-2")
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
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
