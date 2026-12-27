"""US8405918B2/embodiment-2: six-element compact zoom at three positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (5.15, 3.03, 39.24, 15.331, 4.096, 2.991),
    2: (10.47, 4.32, 20.49, 5.77, 9.719, 2.383),
    3: (21.3, 6.83, 10.24, 0.7, 19.557, 2.161),
}

ASPHERES = {  # K, A4, A6, A8, A10
    3: (-1, -2.47446e-04, -6e-06, 1.077737e-07, -6.25208e-09),
    4: (-1, -5.13693e-04, -7e-06, 2.075475e-08, -6.430719e-09),
    9: (-1, -6.36161e-03, -6.21333e-04, 5.5e-05, -5e-06),
    10: (-1, -2.74547e-03, -3.86644e-04, 5.9e-05, -1e-06),
    11: (-1, 6.09391e-04, -1.41841e-04, 1e-05, -1.990406e-07),
    12: (-1, 1.32434e-03, -2.00129e-04, 1.3e-05, -2.541522e-07),
}


def rows(d4, d10, d12):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 16."""
    return [
        (-380.913, 0.6, (1.618, 63.4)),
        (6.1919, 2.0, None),
        (10.3116, 1.52, (1.63219, 23.0)),
        (16.8852, d4, None),
        (INF, -0.3, None),
        (5.2099, 2.409, (1.88047, 40.1)),
        (-7.0047, 0.7, (1.75211, 25.1)),
        (6.6469, 0.75, None),
        (6.7227, 0.603, (1.5247, 56.2)),
        (5.9704, d10, None),
        (41.7827, 1.6, (1.5247, 56.2)),
        (-12.1076, d12, None),
        (INF, 0.1, (1.45847, 67.8)),
        (INF, 0.0, None),
        (INF, 0.5, (1.56883, 56.0)),
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0):
    lens = Optic("US8405918B2/embodiment-2")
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
            is_stop=i == 5,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    if angle:
        lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for number, (focal, f_number, angle, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number, angle if number == 1 else 0.0)
    out[f"f_{number}"] = value(lens.paraxial.f2())
    if number == 1:
        lens.ray_tracer.set_aiming("robust")
        out["ih_1"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
