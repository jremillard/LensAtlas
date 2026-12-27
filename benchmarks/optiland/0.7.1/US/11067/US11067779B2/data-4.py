"""US11067779B2/data-4: zoom lens, 21 elements, 51.5 to 82.52 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d14, d15, d24, d27, d37
    1: (51.5, 1.85, 4.87, 8.66, 2.58, 12.03, 3.82, 21.94),
    2: (64.0, 1.85, 16.41, 3.86, 4.66, 10.9, 3.52, 20.02),
    3: (82.52, 1.85, 22.43, 0.46, 1.0, 12.87, 1.95, 21.99),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 1.50075e-06, 2.3946e-09, 2.61791e-13),
    13: (0.0, -1.50233e-06, -6.46557e-10, 1.62915e-12),
    16: (0.0, -2.14142e-06, -2.30048e-10, 0.0),
    28: (0.0, -8.96894e-07, 9.38652e-10, 3.91074e-13),
    37: (0.0, 5.54143e-06, -1.99348e-09, 0.0),
}  # fmt: skip


def rows(d5, d14, d15, d24, d27, d37):
    """Surfaces 1 to 39: radius, thickness, (index, Abbe number)."""
    return [
        (111.453, 2.4, (1.95906, 17.5)),  # 1
        (70.161, 6.4, (1.7725, 49.6)),
        (206.857, 0.0, None),
        (71.288, 6.31, (1.7725, 49.6)),
        (287.404, d5, None),  # 5
        (59.612, 1.5, (1.72916, 54.7)),
        (24.398, 8.57, None),
        (-81.842, 1.5, (1.76802, 49.2)),
        (89.992, 0.48, None),
        (48.337, 4.1, (2.00069, 25.5)),  # 10
        (-316.26, 1.5, (1.497, 81.6)),
        (95.575, 5.43, None),
        (-35.973, 1.5, (1.6935, 53.2)),
        (-118.318, d14, None),
        (INF, d15, None),  # 15: stop
        (67.194, 3.7, (1.55332, 71.7)),
        (-429.904, 0.98, None),
        (45.484, 5.35, (1.59282, 68.6)),
        (-610.591, 0.98, None),
        (36.144, 1.9, (1.68893, 31.1)),  # 20
        (30.168, 1.1, None),
        (36.403, 1.85, (1.68893, 31.1)),
        (20.264, 4.9, (1.53775, 74.7)),
        (36.132, d24, None),
        (-48.791, 3.05, (1.51633, 64.1)),  # 25
        (-27.699, 1.9, (1.51742, 52.4)),
        (-284.366, d27, None),
        (57.717, 5.55, (1.59201, 67)),
        (-143.001, 0.5, None),
        (66.073, 5.55, (1.59282, 68.6)),  # 30
        (-143.001, 0.5, None),
        (62.438, 5.0, (1.59282, 68.6)),
        (-233.661, 2.0, (1.6727, 32.1)),
        (55.581, 10.63, None),
        (-34.21, 1.5, (1.51823, 58.9)),  # 35
        (44.643, 6.2, (1.83481, 42.7)),
        (-180.811, d37, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11067779B2/data-4")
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
    # From surface 37, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[36:-1])
    )
print(json.dumps(out))
