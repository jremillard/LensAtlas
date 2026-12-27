"""US9866758B2/example-3: zoom lens, 15 elements, 3.5 to 290 mm, f/3.5 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d15, d16, d23, d25, d28
    1: (3.5, 3.5, 0.75, 26.69, 20.18, 2.85, 5.24, 6.76),
    2: (12.09, 4.5, 7.5, 9.8, 5.24, 5.22, 14.92, 13.91),
    3: (290.0, 8.0, 78.02, 0.4, 0.2, 10.06, 32.44, 3.95),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 9.56498e-05, -1.09325e-06, 2.80584e-08),
    9: (0.0, 7.34613e-05, -1.60912e-06, 3.0154e-08),
    17: (-0.998896, 2.46537e-06, 1.08585e-06, 4.55958e-09),
    18: (0.0, 2.92779e-05, 1.46765e-06, -4.15789e-09),
}  # fmt: skip


def rows(d5, d15, d16, d23, d25, d28):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (100.576, 1.45, (1.83481, 42.7)),  # 1
        (53.078, 6.5, (1.43875, 94.9)),
        (-196.899, 0.05, None),
        (46.003, 4.0, (1.43875, 94.9)),
        (191.187, d5, None),  # 5
        (400.145, 0.75, (1.883, 40.8)),
        (8.633, 2.84, None),
        (26.884, 0.6, (1.85135, 40.1)),
        (17.086, 2.27, None),
        (-45.837, 0.6, (2.001, 29.1)),  # 10
        (45.837, 0.1, None),
        (20.287, 2.45, (1.95906, 17.5)),
        (-72.089, 0.32, None),
        (-38.223, 0.5, (1.883, 40.8)),
        (-101.244, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (10.106, 4.0, (1.55332, 71.7)),
        (-37.38, 0.17, None),
        (27.733, 0.6, (1.804, 46.6)),
        (10.636, 0.3, None),  # 20
        (12.372, 0.6, (2.001, 29.1)),
        (9.073, 3.45, (1.497, 81.5)),
        (-60.15, d23, None),
        (28.193, 0.7, (1.48749, 70.2)),
        (13.443, d25, None),  # 25
        (21.778, 2.45, (1.883, 40.8)),
        (-25.013, 0.5, (2.00069, 25.5)),
        (134.662, d28, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 1.0, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9866758B2/example-3")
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
print(json.dumps(out))
