"""US9250423B2/embodiment-6: zoom lens, 12 elements, 45.399 to 143.999 mm, f/4.16 to 5.73. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d3, d8, d16, d18, d20
    1: (45.3994, 4.16058, 13.4748, 6.1496, 17.4167, 1.5503, 17.6337, 0.7798),
    2: (80.5639, 5.24377, 7.5784, 20.899, 7.5815, 4.0892, 18.1995, 7.5101),
    3: (143.9985, 5.72593, 4.2741, 43.9473, 0.7104, 1.6689, 23.8502, 11.1508),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 1.30763e-05, -2.39796e-09, -2.74094e-10, 1.68008e-12),
    16: (0.0, 1.04325e-05, -1.48885e-07, 5.14584e-09, -5.08728e-11),
}  # fmt: skip


def rows(d3, d8, d16, d18, d20):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (51.5716, 1.1, (1.8061, 33.3)),  # 1
        (34.0614, 4.1936, (1.5168, 64.2)),
        (-267.7579, d3, None),
        (-137.8821, 0.7, (1.8061, 33.3)),
        (16.2485, 2.2436, (1.94595, 18)),  # 5
        (54.0338, 1.1229, None),
        (-55.9824, 0.7, (1.72825, 28.3)),
        (76.0743, d8, None),
        (20.8077, 3.0412, (1.80998, 40.9)),
        (-109.5218, 0.2684, None),  # 10
        (13.9592, 3.5218, (1.72916, 54.7)),
        (-161.9473, 1.4575, (2.001, 29.1)),
        (11.2065, 3.6753, None),
        (INF, 2.5127, None),  # 14: stop
        (23.5497, 1.8235, (1.55332, 71.7)),  # 15
        (-92.8783, d16, None),
        (41.0017, 0.6, (1.7725, 49.6)),
        (17.4989, d18, None),
        (-23.2937, 0.7, (1.48749, 70.4)),
        (-56.8192, d20, None),  # 20
        (-67.5321, 2.2042, (1.84666, 23.8)),
        (-27.7449, 18.505, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9250423B2/embodiment-6")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
