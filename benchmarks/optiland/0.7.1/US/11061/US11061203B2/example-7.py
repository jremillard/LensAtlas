"""US11061203B2/example-7: zoom lens, 11 elements, 12.06 to 48.26 mm, f/1.75 to 4.2. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17, d22
    1: (12.06, 1.75, 41.7, 49.34, 0.92, 1.58, 11.44),
    2: (23.8, 2.8, 24.31, 27.44, 5.94, 28.29, 1.61),
    3: (48.26, 4.2, 12.56, 5.54, 14.83, 41.91, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -1.30185e-05, 3.9668e-08, -2.2532e-10, 6.55663e-13, 5.58643e-15),
    9: (0.0, 2.67549e-06, 2.76907e-08, 1.16606e-10, -1.77003e-12, 1.27104e-14),
}  # fmt: skip


def rows(d6, d15, d17, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (191.892, 2.0, (1.83481, 42.7)),  # 1
        (21.122, 11.88, None),
        (-48.942, 1.5, (1.48749, 70.2)),
        (176.773, 2.0, None),
        (63.664, 2.68, (1.89286, 20.4)),  # 5
        (243.745, d6, None),
        (INF, 2.11, None),  # 7: stop
        (45.281, 5.16, (1.58313, 59.4)),
        (-72.2, 3.0, None),
        (22.298, 6.06, (1.497, 81.5)),  # 10
        (-65.669, 2.28, None),
        (68.647, 0.9, (1.90366, 31.3)),
        (17.579, 2.45, None),
        (39.276, 3.3, (1.497, 81.5)),
        (-36.706, d15, None),  # 15
        (-50.271, 0.8, (1.497, 81.5)),
        (27.179, d17, None),
        (27.447, 6.09, (1.83481, 42.7)),
        (-75.046, 1.2, (1.68893, 31.1)),
        (21.558, 2.04, None),  # 20
        (34.199, 4.14, (1.497, 81.5)),
        (-85.407, d22, None),
        (INF, 1.2, (1.51633, 64.1)),
        (INF, 4.35, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11061203B2/example-7")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
