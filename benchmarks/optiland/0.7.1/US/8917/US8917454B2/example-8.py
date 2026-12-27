"""US8917454B2/example-8: zoom lens, 5 elements, 6.92 to 19.56 mm, f/3.96 to 5.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d11
    1: (6.92, 3.96, 20.33, 8.1),
    2: (19.56, 5.94, 1.41, 19.13),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-8.4050529, 1.662888e-03, -4.2100664e-04, 1.6475991e-04, 3.5785666e-05, -1.7642403e-05, -1.6855105e-06, 7.6645902e-07, 2.3363698e-08, -1.8215668e-08, 1.1650664e-09),
    2: (-0.7304449, 1.477935e-03, 9.8292456e-04, -5.3978142e-04, 3.9787588e-04, -7.7951201e-05, -2.4137627e-06, 7.2965976e-07, 7.7374343e-08, 2.0477469e-08, -4.2421982e-09),
    4: (-0.7315294, -1.4837013e-04, -5.6177095e-04, 2.7863028e-04, -1.2773099e-04, 8.6884677e-06, 3.9476644e-06, -2.7075149e-07, -4.5563847e-08, -1.0888842e-08, 2.0378314e-09),
    6: (-6.8766702, -8.7397506e-04, 2.8383604e-03, -1.3072333e-03, 2.7826944e-04, 3.6328143e-05, -7.9576196e-06, -9.9610375e-06, 2.2972963e-06, 0.0, 0.0),
    8: (-9.5183759, 5.976064e-04, -1.6739549e-03, 1.2789514e-03, -4.2123552e-04, -1.2998849e-04, 1.7980115e-05, 3.916318e-05, -8.3255838e-06, 0.0, 0.0),
    9: (-2.1117759, 1.3955682e-04, 6.6924237e-04, 4.1350513e-04, -4.9795448e-04, -4.1384977e-05, 2.9921492e-05, 1.9148945e-05, -2.3754123e-06, 0.0, 0.0),
    10: (-2.1146718, 1.0084401e-03, 4.9125931e-04, -1.6272755e-04, -2.5316441e-05, -2.7576484e-05, -1.3031535e-05, -9.9817777e-07, 5.1313893e-06, 0.0, 0.0),
    11: (-3.181408, 9.3223119e-04, -7.0431249e-04, 7.8965144e-05, -1.6754097e-05, -2.7653093e-05, -5.0026142e-06, 2.4893074e-06, 1.4055674e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (220.653, 1.7, (1.53389, 56)),  # 1
        (5.3806, 2.45, None),
        (13.1537, 2.1, (1.58364, 30.3)),
        (31.6078, d4, None),
        (INF, 0.4, None),  # 5: stop
        (8.2409, 2.67, (1.53389, 56)),
        (-14.2284, 1.41, None),
        (77.244, 0.8, (1.63355, 23.6)),
        (8.2989, 2.04, None),
        (-23.0224, 1.34, (1.58913, 61.1)),  # 10
        (-8.4063, d11, None),
        (INF, 0.8, (1.5168, 64.2)),
        (INF, 4.89, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8917454B2/example-8")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
