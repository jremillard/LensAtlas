"""US8917454B2/example-9: zoom lens, 5 elements, 7.05 to 19.94 mm, f/4 to 6.21. Optiland 0.7.1.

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
    1: (7.05, 4.0, 19.91, 9.04),
    2: (19.94, 6.21, 2.06, 20.58),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-8.5665234, 2.4192415e-03, -4.4731871e-04, 1.7496179e-04, 3.4792988e-05, -1.8101342e-05, -1.6667021e-06, 7.7816384e-07, 2.2474458e-08, -1.8269282e-08, 1.1719551e-09),
    2: (-0.5318686, 2.378481e-03, 9.4379455e-04, -5.3494218e-04, 3.9776977e-04, -7.9143834e-05, -2.4294891e-06, 7.2836849e-07, 7.6172436e-08, 2.0119815e-08, -4.1627089e-09),
    4: (-1.2005371, -6.3007061e-05, -6.1059397e-04, 3.0623013e-04, -1.2494153e-04, 8.6428763e-06, 3.930585e-06, -2.8048845e-07, -4.7799602e-08, -1.0355952e-08, 2.1349858e-09),
    6: (-6.6120555, -1.0376105e-03, 3.304949e-03, -1.4553319e-03, 2.7405038e-04, 3.1968874e-05, -8.1301284e-06, -1.0193861e-05, 2.3546195e-06, 0.0, 0.0),
    8: (3.0218954, 3.002732e-03, -2.1664072e-03, 1.2801072e-03, -4.2011643e-04, -1.2891568e-04, 1.8872516e-05, 3.9276745e-05, -8.5500394e-06, 0.0, 0.0),
    9: (-2.0955427, 2.9841267e-03, 6.4405911e-04, 1.9239372e-04, -4.9887499e-04, -4.1843075e-05, 2.9754706e-05, 1.9428754e-05, -2.4287579e-06, 0.0, 0.0),
    10: (-1.7535765, 1.7909313e-03, 1.1806457e-04, -1.5662827e-04, -2.6491528e-05, -2.8602475e-05, -1.3386085e-05, -6.4350812e-07, 5.3285179e-06, 0.0, 0.0),
    11: (-2.7736191, 1.1495982e-03, -1.1042296e-03, 1.0041498e-04, -1.4063624e-05, -2.551394e-05, -4.8680042e-06, 2.546513e-06, 1.4034663e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (302.0502, 1.7, (1.53389, 56)),  # 1
        (5.6, 2.52, None),
        (9.7968, 1.8, (1.63355, 23.6)),
        (14.5928, d4, None),
        (INF, 0.4, None),  # 5: stop
        (7.2538, 2.8, (1.53389, 56)),
        (-7.7898, 0.15, None),
        (-17.4785, 1.04, (1.58364, 30.3)),
        (8.2962, 2.07, None),
        (-18.9287, 1.39, (1.53389, 56)),  # 10
        (-7.7084, d11, None),
        (INF, 0.8, (1.5168, 64.2)),
        (INF, 5.27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8917454B2/example-9")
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
