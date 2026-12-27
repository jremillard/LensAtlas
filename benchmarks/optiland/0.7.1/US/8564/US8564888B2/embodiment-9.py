"""US8564888B2/embodiment-9: seven-element zoom lens at three positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

POSITIONS = [  # f, F-number, half field, d3, d9, d11, d13
    (4.538, 3.339, 36.312, 4.526, 0.863, 1.028, 1.714),
    (7.64, 4.651, 21.178, 2.251, 0.766, 3.465, 1.655),
    (12.88, 5.209, 12.323, 0.195, 4.061, 2.347, 1.526),
]

ASPHERES = {  # K, A4, A6, A8
    1: (-55.536, -9.0598e-03, 1.14637e-03, -5.5175e-05),
    2: (-5.943, 0, 0, 0),
    3: (3.375, -8.51272e-03, 1.43185e-03, -6.70214e-05),
    4: (-2.992, 1.71186e-02, -1.00737e-03, 4.64173e-04),
    5: (-0.989, 8.39214e-03, -8.19252e-04, 2.03175e-04),
    7: (0.788, 5.33856e-03, -1.80989e-03, -4.20069e-04),
    9: (1.499, 6.20768e-03, -5.6449e-04, -1.23795e-04),
    10: (958794.047, 1.75804e-03, 1.99109e-03, -4.76253e-04),
    11: (-0.095, 3.52958e-03, 1.43329e-03, -3.48716e-04),
    12: (-0.216, 0, 0, 0),
    13: (-0.637, 4.61435e-04, -1.26973e-04, -1.09864e-06),
}


def rows(d3, d9, d11, d13):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 15."""
    return [
        (-19.3192, 0.4988, (1.76802, 49.24)),
        (3.7522, 0.4683, (1.63387, 23.38)),
        (11.3663, d3, None),
        (2.6413, 0.8593, (1.6935, 53.21)),
        (-9.2555, 0.1569, None),
        (INF, 0.1202, None),
        (6.3775, 0.6959, (1.76802, 49.24)),
        (-17.746, 0.4046, (1.84666, 23.78)),
        (2.576, d9, None),
        (-2150.7307, 0.4011, (1.58913, 61.14)),
        (8.3413, d11, None),
        (-7.5498, 0.9821, (1.82114, 24.06)),
        (-4.0253, d13, None),
        (INF, 0.3796, (1.51633, 64.14)),
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8564888B2/embodiment-9")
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
            is_stop=i == 6,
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
for n, (focal, f_number, angle, *spaces) in enumerate(POSITIONS, start=1):
    lens = build(rows(*spaces), focal / f_number, angle)
    out[f"f_{n}"] = value(lens.paraxial.f2())
    # Cut after surface 13, the last with power: back focus with the plate as air.
    y, u = build(rows(*spaces)[:13], focal / f_number, angle).paraxial.marginal_ray()
    out[f"bf_{n}"] = -value(y[-2]) / value(u[-2])
    if n == 1:
        lens.ray_tracer.set_aiming("robust")
        out["ih_1"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
