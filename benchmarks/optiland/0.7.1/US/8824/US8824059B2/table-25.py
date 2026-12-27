"""US8824059B2/table-25: nine-element zoom at three positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

POSITIONS = {  # focal length, F-number, half field, d7, d9, d17, d21
    1: (5.14, 2.8, 46.898, 3, 22.715, 10.612, 0.530339),
    2: (10, 3.7, 23.449, 1.442, 7.586, 17.692, 0.530854),
    3: (14.8, 4.6, 23.449, 1.242, 2.431, 24.185, 0.529922),
}

ASPHERES = {  # K, A4, A6, A8
    3: (0, -1.048e-04, -7.507e-07, -7.366e-10),
    11: (0, -2.076e-05, -9.827e-07, 0),
    12: (0, 1.829e-04, -2.536e-06, 4.266e-08),
    16: (0, 9.436e-05, -4.178e-06, 0),
    17: (0, 3.574e-04, 3.691e-06, 0),
}


def rows(d7, d9, d17, d21):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 21."""
    return [
        (38.612, 1.5, (1.8042, 46.5)),
        (17.016, 0.2, (1.52972, 42.7)),
        (12.435, 0.806, None),
        (17.37, 1.3, (1.83481, 42.7)),
        (7.946, 4.755, None),
        (3687.143, 1.3, (1.7725, 49.6)),
        (18.154, d7, None),
        (17.059, 2.685, (1.84666, 23.8)),
        (105.104, d9, None),
        (INF, 1, None),
        (8.303, 4.667, (1.4971, 81.6)),
        (614.983, 0.158, None),
        (20.363, 3.239, (1.497, 81.6)),
        (-14.892, 2.02, (1.834, 37.3)),
        (11.71, 0.51, None),
        (11.005, 3.273, (1.59891, 65.2)),
        (-21.331, d17, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 0.62, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8824059B2/table-25")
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
            is_stop=i == 10,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for name, (focal, f_number, angle, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number, angle)
    out[f"f_{name}"] = value(lens.paraxial.f2())
    y, u = lens.paraxial.marginal_ray()  # y[-2], u[-2]: at and after surface 21
    out[f"bf_{name}"] = -value(y[-2]) / value(u[-2])
    if name == 1:
        lens.ray_tracer.set_aiming("robust")
        out["ih_1"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
