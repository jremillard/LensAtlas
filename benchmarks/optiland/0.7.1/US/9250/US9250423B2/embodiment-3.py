"""US9250423B2/embodiment-3: zoom lens, 12 elements, 45.401 to 144.001 mm, f/4.16 to 5.75. Optiland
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
    1: (45.4005, 4.16037, 13.4268, 4.4176, 17.4988, 1.5617, 16.5255, 0.45),
    2: (80.8562, 5.15805, 7.5308, 21.5229, 8.1418, 3.6506, 16.7265, 7.5169),
    3: (144.0012, 5.75168, 4.2732, 42.5108, 0.6596, 2.0432, 21.1207, 12.2123),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 1.25211e-05, -8.48582e-09, -1.05629e-10, 4.12001e-13),
    16: (0.0, 1.28377e-05, -2.64327e-07, 9.90524e-09, -1.19349e-10),
}  # fmt: skip


def rows(d3, d8, d16, d18, d20):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (47.2982, 1.1, (1.834, 37.3)),  # 1
        (32.63, 4.3425, (1.48749, 70.4)),
        (-235.225, d3, None),
        (-139.2192, 0.7, (1.8061, 33.3)),
        (16.4864, 2.2197, (1.94595, 18)),  # 5
        (51.1151, 1.1363, None),
        (-61.7451, 0.7, (1.72825, 28.3)),
        (78.4439, d8, None),
        (20.6996, 3.0989, (1.80998, 40.9)),
        (-113.5913, 0.715, None),  # 10
        (13.88, 3.4855, (1.72916, 54.7)),
        (-114.7639, 1.3494, (2.001, 29.1)),
        (11.2359, 3.8569, None),
        (INF, 1.5, None),  # 14: stop
        (22.3782, 3.349, (1.5176, 63.5)),  # 15
        (-90.3106, d16, None),
        (40.3932, 0.6, (1.7725, 49.6)),
        (17.0638, d18, None),
        (-21.417, 0.7, (1.48749, 70.4)),
        (-46.6844, d20, None),  # 20
        (-66.8239, 2.2364, (1.84666, 23.8)),
        (-27.3195, 19.0847, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9250423B2/embodiment-3")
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
