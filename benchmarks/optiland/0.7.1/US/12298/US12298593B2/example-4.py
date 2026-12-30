"""Wide-angle lens, 12 elements, 23 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-1.0, 1.01451e-05, 3.09662e-10, 2.61797e-11, -5.26695e-14, 4.911e-17),
    17: (-1.0, -4.44232e-05, -7.92259e-08, -9.22854e-10, 6.75991e-12, -5.7395e-14),
    21: (1.0933, 0.000110413, -7.62492e-07, 5.30334e-09, -2.2514e-11, 4.0859e-14),
    23: (0.0, -7.16079e-05, 4.39983e-07, -2.36885e-09, 7.66187e-12, -1.0235e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (105.173, 2.5, 1.717),  # 1
    (28.0761, 6.9819, None),
    (54.1318, 2.0, 1.56883),
    (19.1358, 12.2439, None),
    (-1386.9567, 3.2295, 1.903658),  # 5
    (-106.4455, 2.3599, None),
    (-63.4529, 3.3027, 1.62004),
    (29.5793, 7.1269, 1.8515),
    (-2671.719, 2.3092, None),
    (42.2306, 5.3571, 1.8515),  # 10
    (-303.1326, 5.9052, None),
    (INF, 0.0, None),
    (58.1267, 4.514, 1.49782),
    (-67.7518, 2.515, 1.80809),
    (464.6438, 4.0403, None),  # 15
    (INF, 8.5116, None),
    (-58.9498, 2.0443, 1.860999),
    (-56.5635, 1.393, None),
    (119.9079, 7.3545, 1.49782),
    (-17.3792, 3.7419, None),  # 20
    (-27.6859, 1.3, 1.68948),
    (41.8186, 1.7994, None),
    (39.3203, 3.4174, 1.80835),
    (INF, 18.4523, None),
    (INF, 1.6, 1.5168),  # 25
    (INF, 0.9866, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12298593B2/example-4")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[22:-1])
print(json.dumps(out))
