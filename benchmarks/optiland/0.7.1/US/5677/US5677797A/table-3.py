"""Magnifier with relay for a head-worn display, 14.9999 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1
EPD = 0.75  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 3.6562e-05, -3.6438e-07, -3.6062e-10, 6.6081e-12, 1.7679e-14, -1.2069e-16),
    5: (0.0, -2.9376e-06, 2.4968e-10, 2.427e-12, 1.781e-15, -3.8721e-18, 1.4407e-21),
    7: (-3.0, 8.534e-05, -9.5896e-07, 1.2808e-08, -1.5451e-10, -2.6787e-12, 5.019e-14),
    8: (0.0, 0.00013609, -1.1981e-07, -3.2628e-08, 4.607e-11, 7.3363e-12, -6.2999e-14),
    10: (4.9135, -0.0006588, 1.6493e-06, 1.5797e-08, -1.0563e-10, -2.953e-12, 1.8482e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 20.0, None),  # 1
    (-32.302, 8.0, 1.49354),
    (-18.3471, 54.19995, None),
    (118.5313, 19.47312, 1.49354),
    (-49.4826, 100.1716, None),  # 5
    (15.9114, 11.0, 1.49354),
    (-15.4065, 2.38381, None),
    (-13.9051, 2.0, 1.59495),
    (-323.8162, 13.40627, None),
    (26.7236, 5.0, 1.49354),  # 10
    (-11.2537, 9.45891, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5677797A/table-3")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
