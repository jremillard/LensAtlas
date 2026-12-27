"""US11966030B2/example-9: zoom lens, 12 elements, 24.232 to 48.463 mm, f/4.64 to 5.7. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d7, d19
    1: (24.232, 4.64, 30.183, 1.0),
    2: (37.772, 4.88, 11.472, 14.213),
    3: (48.463, 5.7, 4.085, 24.646),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    10: (0.0, 1.4951659e-04, -5.8044374e-06, -1.5749888e-07, 7.4326647e-08, -2.2227321e-08, 2.127656e-09, -7.7805047e-11),
    11: (0.0, 2.1394243e-04, -6.902059e-06, 6.5613684e-07, -9.1963584e-08, 7.8292688e-09, -4.7593712e-10, -9.3255943e-12),
}  # fmt: skip


def rows(d7, d19):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (49.62542, 1.5, (1.963, 24.11)),  # 1
        (23.94581, 6.878, None),
        (64.00404, 1.5, (1.72916, 54.68)),
        (25.10976, 8.985, None),
        (-64.45664, 0.96, (1.48749, 70.39)),  # 5
        (30.30271, 6.75, (1.95375, 32.32)),
        (-1849.80094, d7, None),
        (18.50187, 7.0, (1.59522, 67.73)),
        (-52.87445, 1.0, None),
        (-27.93008, 2.396, (1.5866, 59.01)),  # 10
        (-94.28961, 1.75, None),
        (INF, 1.674, None),  # 12: stop
        (-29.9496, 0.85, (1.673, 38.26)),
        (35.25218, 4.06, (1.53775, 74.7)),
        (-15.87563, 1.033, None),  # 15
        (26.58098, 0.85, (1.744, 44.79)),
        (21.56987, 11.132, None),
        (-29.48283, 0.85, (1.69895, 30.13)),
        (-41.07208, d19, None),
        (-165.69742, 5.341, (1.497, 81.61)),  # 20
        (-33.54719, 1.5, (1.90525, 35.04)),
        (-54.73449, 23.578, None),
        (INF, 2.85, (1.5168, 64.2)),
        (INF, 1.095, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11966030B2/example-9")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
print(json.dumps(out))
