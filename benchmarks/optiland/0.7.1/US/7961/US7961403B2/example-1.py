"""US7961403B2/example-1: zoom lens, 10 elements, 6 to 12.04 mm, f/3.6 to 3.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d19, d21
    1: (6.0, 3.6, 0.6, 29.74, 4.62, 7.12),
    2: (23.98, 4.42, 15.79, 8.98, 3.62, 13.84),
    3: (71.98, 4.94, 25.62, 1.04, 13.95, 7.97),
    4: (44.18, 4.65, 21.74, 3.84, 5.95, 14.16),
    5: (12.04, 3.99, 8.59, 17.0, 3.94, 10.55),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.909166, -4.31754e-05, 3.48961e-07, 1.04721e-08),
}  # fmt: skip


def rows(d5, d11, d19, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (58.439, 1.2, (1.84666, 23.9)),  # 1
        (32.907, 4.0, (1.51633, 64.2)),
        (-167.445, 0.2, None),
        (27.301, 2.7, (1.58313, 59.4)),
        (100.035, d5, None),  # 5
        (256.527, 1.0, (1.883, 40.8)),
        (7.841, 3.0, None),
        (-623.051, 0.5, (1.713, 53.9)),
        (21.77, 0.3, None),
        (11.119, 1.7, (1.92286, 18.9)),  # 10
        (19.586, d11, None),
        (INF, -0.3, None),  # 12: stop
        (8.112, 2.3, (1.58313, 59.4)),
        (-38.762, 3.0, None),
        (14.902, 0.5, (1.84666, 23.9)),  # 15
        (6.729, 0.9, None),
        (23.425, 1.3, (1.51633, 64.1)),
        (566.319, 1.0, None),
        (INF, d19, None),
        (14.19, 2.2, (1.48749, 70.2)),  # 20
        (-116.898, d21, None),
        (INF, 1.0, (1.49831, 65.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7961403B2/example-1")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
print(json.dumps(out))
