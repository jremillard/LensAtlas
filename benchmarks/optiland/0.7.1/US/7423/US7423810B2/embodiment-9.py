"""US7423810B2/embodiment-9: zoom lens, 10 elements, 5.74 to 32.95 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d3, d11, d17, d19, d21; F/4 is assumed, no result depends on it
    1: (5.74, 4.0, 0.8, 22.523, 4.084, 5.247, 1.10991),
    2: (13.76, 4.0, 10.5, 13.899, 14.809, 3.128, 1.040884),
    3: (32.95, 4.0, 13.956, 1.4, 28.879, 1.572, 1.118901),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -5.08e-05, 9.81e-07, -4.41e-08, 6.96e-10),
    15: (0.0, -4.05e-04, 1.04e-05, -3.41e-06, 1.69e-07),
    18: (0.0, 5.27e-05, 7.1e-06, -4.43e-07, 1.03e-08),
}  # fmt: skip


def rows(d3, d11, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (30.086, 1.0, (1.84666, 23.8)),  # 1
        (24.017, 3.874, (1.72916, 54.7)),
        (1954.763, d3, None),
        (74.915, 1.0, (1.834, 37.3)),
        (8.337, 3.931, None),  # 5
        (-47.553, 11.0, (1.58913, 61.3)),
        (-58.305, 0.0, None),
        (-58.305, 0.8, (1.8047, 41)),
        (23.245, 0.792, None),
        (27.601, 2.3, (1.84666, 23.8)),  # 10
        (-54.051, d11, None),  # 11: stop
        (INF, 0.9, None),
        (7.671, 1.8, (1.72916, 54.7)),
        (43.205, 1.619, None),
        (8.099, 1.9, (1.66547, 55.2)),  # 15
        (35.395, 0.7, (1.84666, 23.8)),
        (4.894, d17, None),
        (10.112, 1.791, (1.66547, 55.2)),
        (118.498, d19, None),
        (INF, 2.1, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7423810B2/embodiment-9")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
