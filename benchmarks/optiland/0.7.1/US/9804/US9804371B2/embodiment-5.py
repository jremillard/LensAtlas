"""US9804371B2/embodiment-5: zoom lens, 8 elements, 10.36 to 34.94 mm, f/2.06 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6

POSITIONS = {  # focal length, F-number, d4, d6, d15, d17
    1: (10.36, 2.06, 16.5, 0.0, 5.86, 5.26),
    2: (14.32, 3.56, 10.58, 0.18, 10.95, 4.56),
    3: (34.94, 5.0, 1.32, -0.03, 32.78, 2.73),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -2.81207e-05, 1.41083e-06, -2.49004e-08, 1.76226e-10, -3.30667e-13),
    2: (-0.254449, -6.03619e-05, 1.07517e-06, -4.9882e-09, -3.58811e-10, 4.04805e-12),
    7: (-0.145588, -6.66498e-05, -2.86358e-07, 2.56849e-09, 0.0, 0.0),
    8: (0.0, 5.93246e-06, 1.77846e-07, 0.0, 0.0, 0.0),
    17: (0.0, 5.14238e-05, -2.27005e-07, -1.71006e-09, 2.27206e-11, 0.0),
}  # fmt: skip


def rows(d4, d6, d15, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (-43.194, 1.0, (1.85135, 40.1)),  # 1
        (12.779, 2.17, None),
        (18.922, 1.8, (2.00272, 19.3)),
        (47.661, d4, None),
        (INF, 0.0, None),  # 5
        (INF, d6, None),  # 6: stop
        (11.288, 2.21, (1.83481, 42.7)),
        (3755.039, 0.2, None),
        (10.533, 2.65, (1.883, 40.8)),
        (-35.004, 0.45, (1.85478, 24.8)),  # 10
        (6.066, 1.88, None),
        (-43.023, 0.45, (1.64769, 33.8)),
        (-70.845, 2.1, (1.883, 40.8)),
        (-28.678, 0.27, None),
        (INF, d15, None),  # 15
        (95.172, 3.23, (1.59201, 67)),
        (-20.729, d17, None),
        (INF, 1.09, (1.51633, 64.1)),
        (INF, 1.66, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9804371B2/embodiment-5")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
print(json.dumps(out))
