"""Infrared lens system that sees a small part of a panorama enlarged, second version, 3 to 5 µm, 1.6 inch F/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 3.03288e-08, 1.286383e-11, -8.781947e-15, 0.0),
    8: (0.0, 2.410438e-06, -1.551227e-09, 1.554067e-12, -6.317443e-16),
    12: (0.0, 3.698039e-06, -4.152369e-09, 4.04644e-12, -1.756613e-15),
    16: (0.0, -1.411296e-05, 1.010757e-07, -6.708733e-10, 2.111344e-12),
    18: (0.0, 9.824823e-07, -1.017094e-08, -9.98415e-12, 2.237647e-13),
    20: (0.0, 6.102985e-06, 4.596928e-09, 1.913262e-10, -1.462943e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (247.95353, 7.62, 2.4332),  # 1
    (-729.38894, 110.133892, None),
    (82.955892, 2.54, 2.252),
    (24.831802, 65.12814, None),
    (52.947824, 5.08, 2.4332),  # 5
    (129.691892, 161.767266, None),
    (159.960564, 12.7, 2.4332),
    (-62.353952, 6.602273, None),
    (-79.675228, 2.54, 1.4097),
    (47.066454, 102.625398, None),  # 10
    (130.09118, 12.7, 2.4332),
    (-79.374746, 18.615762, None),
    (-32.13862, 2.54, 1.4097),
    (38.908228, 2.27838, None),
    (-124.997464, 2.54, 2.252),  # 15
    (73.69302, 50.446432, None),
    (34.234628, 5.08, 2.4332),
    (-111.422688, 1.23444, None),
    (-76.557124, 2.54, 2.252),
    (-1149.6421, 5.599227, None),  # 20
    (INF, 25.4, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5710661A/table-4")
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
