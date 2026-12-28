"""US7466495B2/embodiment-1: zoom lens, 8 elements, 6.53 to 18.22 mm, f/3.58 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d7, d11, d14, d16
    1: (6.53, 3.58, 0.5, 4.878, 9.837, 3.073),
    2: (10.91, 4.24, 3.408, 1.976, 6.533, 6.371),
    3: (18.22, 5.6, 4.729, 0.635, 2.297, 10.627),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    6: (0.0, 3.9596e-05, -9.9683e-06, 5.0547e-07, -3.7287e-08),
    7: (0.0, 0.00012157, -8.5842e-06, 2.2163e-07, -2.4349e-08),
    9: (0.0, -0.0014, 8.7387e-05, -1.8237e-05, 1.4141e-06),
    12: (0.0, -3.7302e-05, 0.00013268, -1.4089e-05, 8.5456e-07),
    13: (0.0, 0.0004124, 0.00010581, -7.9961e-06, 4.8027e-07),
    15: (0.0, -0.00030719, 1.0178e-06, 1.7193e-07, -2.2714e-08),
}  # fmt: skip


def rows(d7, d11, d14, d16):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (39.615, 0.6, (1.834, 37.34)),  # 1
        (6.878, 1.7, None),
        (INF, 3.5, (1.834, 37.34)),
        (INF, 3.5, (1.834, 37.34)),
        (INF, 0.2, None),  # 5
        (20.631, 2.0, (1.76802, 49.24)),
        (-11.95, d7, None),
        (-22.339, 0.4, (1.5247, 56.24)),
        (49.436, 0.5, None),
        (-9.832, 0.4, (1.78864, 39.58)),  # 10
        (11.596, d11, None),
        (12.38, 1.5, (1.58313, 59.46)),
        (-18.873, 0.1, None),
        (INF, d14, None),  # 14: stop
        (10.506, 1.646, (1.5247, 56.24)),  # 15
        (-13.545, d16, None),
        (17.434, 0.7, (1.92286, 20.88)),
        (6.195, 1.5, None),
        (13.522, 1.5, (1.5247, 56.24)),
        (-45.934, 9.879, None),  # 20
        (INF, 0.8, (1.5168, 64.2)),
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7466495B2/embodiment-1")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
