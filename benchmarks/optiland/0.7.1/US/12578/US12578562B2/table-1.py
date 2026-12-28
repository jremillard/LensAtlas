"""US12578562B2/table-1: wide-angle lens, 19 elements, 16.5 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 16.5 / 2.91
HALF_FIELD = 52.752

ROWS = [  # radius, thickness, (index, Abbe number)
    (104.5721, 2.8, (1.82098, 42.5)),  # 1
    (17.0784, 9.901, None),
    (60.0168, 2.0, (1.82098, 42.5)),
    (39.8844, 8.959, None),
    (-47.0446, 1.7, (1.456, 91.37)),  # 5
    (99.5616, 0.2, None),
    (69.7654, 4.418, (2.00069, 25.46)),
    (-360.6089, 31.4289, None),
    (50.9989, 1.1, (1.963, 24.11)),
    (26.0, 5.6, (1.6727, 32.18)),  # 10
    (-343.9963, 7.01271, None),
    (INF, 0.0, None),
    (51.3179, 3.6, (1.81666, 29.3)),
    (546.1825, 0.2, None),
    (55.6602, 1.2, (1.84666, 23.8)),  # 15
    (25.9737, 8.1, (1.48749, 70.32)),
    (-49.8592, 1.0009, None),
    (INF, 3.685, None),  # 18: stop
    (-47.2832, 1.1, (1.95375, 32.33)),
    (-294.7144, 1.387, None),  # 20
    (-67.3393, 1.1, (1.95375, 32.33)),
    (97.3774, 0.2, None),
    (40.3224, 3.3, (1.92286, 20.88)),
    (-773.0582, 1.5, None),
    (INF, 6.55312, None),  # 25
    (73.8132, 1.1, (1.95375, 32.33)),
    (20.7413, 6.0, (1.49782, 82.57)),
    (-161.3154, 0.2, None),
    (26.696, 9.3, (1.49782, 82.57)),
    (-23.874, 1.2, (1.95375, 32.33)),  # 30
    (-34.0639, 2.8483, None),
    (636.0259, 3.55, (1.80809, 22.74)),
    (-42.6926, 0.2, None),
    (-54.4744, 1.4, (1.85108, 40.12)),
    (98.1829, 7.40501, None),  # 35
    (-22.0542, 1.4, (1.82098, 42.5)),
    (-32.0038, 14.91437, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.00559e-06, 5.63388e-09, -7.40263e-12, 3.873e-15),
    2: (-1.0, 3.6066e-06, 9.14891e-09, 1.27298e-11, 1.51889e-13),
    4: (0.0, 4.882e-06, 4.0755e-09, -1.87588e-11, -1.59526e-14),
    35: (0.0, 1.16601e-05, 1.03251e-08, -1.15486e-10, 1.0465e-12),
    37: (0.0, 6.0257e-06, 7.33824e-09, 2.29245e-10, -9.55354e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12578562B2/table-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
