"""US9804371B2/embodiment-6: zoom lens, 8 elements, 9.32 to 26.74 mm, f/2.06 to 5. Optiland 0.7.1.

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
    1: (9.32, 2.06, 16.81, 0.0, 6.09, 5.32),
    2: (12.6, 2.5, 11.62, 0.0, 10.67, 4.77),
    3: (26.74, 5.0, 1.9, 1.33, 27.51, 4.06),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.15918e-05, 1.27248e-06, -2.08357e-08, 1.54523e-10, -3.96399e-13),
    2: (-0.239536, -6.20719e-05, 7.46478e-07, 4.93964e-09, -5.28344e-10, 5.04254e-12),
    7: (0.0345193, -7.64178e-05, -3.51226e-08, 8.98315e-09, 0.0, 0.0),
    8: (0.0, 2.64384e-05, 1.00689e-06, 0.0, 0.0, 0.0),
    17: (0.0, 5.02392e-05, -4.41539e-07, 2.78134e-09, -5.90323e-12, 0.0),
}  # fmt: skip


def rows(d4, d6, d15, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (-149.616, 1.0, (1.85135, 40.1)),  # 1
        (9.923, 2.6, None),
        (14.247, 1.96, (1.92286, 18.9)),
        (25.977, d4, None),
        (INF, 0.0, None),  # 5
        (INF, d6, None),  # 6: stop
        (10.564, 2.44, (1.85135, 40.1)),
        (130.563, 0.2, None),
        (12.238, 2.61, (1.883, 40.8)),
        (-25.332, 0.45, (1.85478, 24.8)),  # 10
        (6.467, 1.6, None),
        (-123.98, 0.45, (1.71736, 29.5)),
        (91.056, 1.16, (1.883, 40.8)),
        (-32.744, 0.38, None),
        (INF, d15, None),  # 15
        (62.493, 3.2, (1.59201, 67)),
        (-23.9, d17, None),
        (INF, 1.09, (1.51633, 64.1)),
        (INF, 1.65, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9804371B2/embodiment-6")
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
