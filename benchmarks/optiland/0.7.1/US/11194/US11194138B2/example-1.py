"""US11194138B2/example-1: zoom lens, 20 elements, 10.77 to 20.39 mm, f/2.59 to 2.83. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d14, d34
    1: (10.77, 2.59, 87.7, 55.3, 41.59),
    2: (20.39, 2.83, 42.56, 4.73, 67.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, 7.78151e-07, 2.96474e-09, -9.89601e-12, 1.96147e-14, -1.33549e-17),
    23: (0.0, 2.04982e-06, -1.1314e-09, 4.59318e-12, -2.39441e-14, 3.5754e-17),
}  # fmt: skip


def rows(d14, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (108.662, 3.5, (1.91082, 35.3)),  # 1
        (32.5, 23.66, None),
        (398.271, 2.1, (1.59282, 68.6)),
        (64.454, 10.72, None),
        (-84.065, 2.0, (1.59522, 67.7)),  # 5
        (41.252, 15.88, (1.762, 40.1)),
        (-66.249, 3.08, None),
        (-48.343, 2.2, (1.59522, 67.7)),
        (46.899, 2.64, None),
        (67.951, 9.4, (1.57501, 41.5)),  # 10
        (-124.361, 5.19, None),
        (-68.304, 1.8, (1.59522, 67.7)),
        (133.428, 4.36, (1.762, 40.1)),
        (-385.931, d14, None),
        (INF, 2.0, None),  # 15: stop
        (493.304, 5.45, (1.95375, 32.3)),
        (-46.058, 1.4, (1.92286, 18.9)),
        (-656.581, 5.44, None),
        (-629.12, 1.75, (1.95375, 32.3)),
        (30.714, 6.2, (1.85896, 22.7)),  # 20
        (-313.967, 1.55, None),
        (32.711, 7.96, (1.456, 90.3)),
        (-101.745, 12.1, None),
        (-46.6, 1.4, (1.7725, 49.6)),
        (68.661, 10.35, (1.43875, 94.7)),  # 25
        (-32.683, 0.8, None),
        (67.058, 12.37, (1.43875, 94.7)),
        (-25.793, 1.8, (1.72916, 54.7)),
        (-65.607, 3.0, None),
        (-110.632, 1.9, (1.7725, 49.6)),  # 30
        (110.632, 7.43, (1.43875, 94.7)),
        (-59.558, 1.0, None),
        (84.489, 4.37, (1.59349, 67)),
        (-2825.008, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11194138B2/example-1")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
