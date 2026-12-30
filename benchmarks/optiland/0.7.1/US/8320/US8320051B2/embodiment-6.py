"""Zoom lens, 10 elements, 6.5036 to 24.5219 mm, f/3.64295 to 6.11128. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d6, d11, d14, d18, d24
    1: (1.78526, 0.5, 8.4203, 5.6166, 2.1535, 2.606993),
    2: (3.08169, 4.7555, 4.1648, 3.6687, 4.1014, 2.648001),
    3: (4.01256, 8.0966, 0.8236, 1.8461, 5.924, 2.65206),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -0.000165904, 4.25212e-06, -1.67809e-07, 2.80373e-09, 0.0),
    6: (0.0, -2.43425e-05, 6.01483e-06, -2.27454e-07, 3.9478e-09, 0.0),
    12: (-1.82624, 0.000260376, -4.56076e-05, 9.52057e-06, -9.05434e-07, 3.09544e-08),
    17: (0.0, -0.00162015, 0.000154323, -1.95751e-05, 5.52127e-07, 0.0),
    18: (0.0, -0.000203161, 0.000238466, -1.88715e-05, 3.68843e-07, 0.0),
    21: (0.0, -0.00222757, 0.000129905, -6.96293e-06, 9.10363e-08, 0.0),
    22: (0.0, -0.00250313, 0.000146871, -8.053e-06, 1.36781e-07, 0.0),
}  # fmt: skip


def rows(d6, d11, d14, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (27.0641, 0.3, 1.92286),  # 1
        (10.8198, 1.951, None),
        (INF, 8.599, 1.84666),
        (INF, 0.3, None),
        (10.9149, 2.6355, 1.58332),  # 5
        (-17.8819, d6, None),
        (-26.1204, 0.3, 1.91082),
        (8.6574, 0.9583, None),
        (-18.1884, 0.3, 1.72),
        (8.8924, 1.0217, 1.94595),  # 10
        (54.2438, d11, None),
        (8.0228, 1.2, 1.5441),
        (49.7917, 0.7, None),
        (INF, d14, None),
        (5.8021, 2.9726, 1.497),  # 15
        (-19.7969, 0.6255, None),
        (15.6567, 0.5, 1.634),
        (8.7503, d18, None),
        (-18.2216, 0.4, 1.92286),
        (18.7996, 2.4255, None),  # 20
        (8.7716, 1.3961, 1.5441),
        (39.0194, 3.8501, None),
        (INF, 0.9, 1.5168),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8320051B2/embodiment-6")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=33.958)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
