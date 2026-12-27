"""US9866758B2/example-6: zoom lens, 14 elements, 3.49 to 290 mm, f/3.5 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d14, d23, d26
    1: (3.49, 3.5, 0.75, 28.81, 19.72, 5.29, 7.97),
    2: (11.78, 4.5, 7.42, 6.13, 10.03, 19.0, 13.92),
    3: (290.0, 8.0, 78.69, 0.4, 0.09, 42.53, 2.84),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 1.38992e-04, -2.45174e-06, 6.04259e-08),
    9: (0.0, 9.55537e-05, -2.48598e-07, 5.31277e-09),
    15: (-0.906973, -1.27074e-05, 1.89998e-06, -5.60601e-09),
    16: (0.0, 2.77052e-05, 2.31537e-06, -1.67388e-08),
}  # fmt: skip


def rows(d5, d13, d14, d23, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (102.159, 1.45, (1.83481, 42.7)),  # 1
        (53.829, 6.8, (1.43875, 94.9)),
        (-185.113, 0.05, None),
        (46.447, 4.65, (1.43875, 94.9)),
        (182.26, d5, None),  # 5
        (-539.006, 0.75, (1.883, 40.8)),
        (8.496, 3.21, None),
        (41.656, 0.6, (1.85135, 40.1)),
        (18.769, 2.33, None),
        (-46.872, 0.6, (2.001, 29.1)),  # 10
        (46.872, 0.1, None),
        (21.507, 2.5, (1.95906, 17.5)),
        (-83.989, d13, None),
        (INF, d14, None),  # 14: stop
        (10.068, 3.6, (1.55332, 71.7)),  # 15
        (-47.055, 1.09, None),
        (24.823, 0.6, (1.804, 46.6)),
        (11.007, 0.25, None),
        (12.827, 0.6, (2.001, 29.1)),
        (8.694, 3.25, (1.497, 81.5)),  # 20
        (-33.176, 0.66, None),
        (35.805, 0.7, (1.48749, 70.2)),
        (13.171, d23, None),
        (25.959, 2.25, (1.883, 40.8)),
        (-30.69, 0.5, (2.00069, 25.5)),  # 25
        (249.251, d26, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9866758B2/example-6")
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
print(json.dumps(out))
