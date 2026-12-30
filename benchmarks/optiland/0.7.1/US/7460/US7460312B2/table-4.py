"""US7460312B2/table-4: zoom lens, 7 elements, 8.12 to 23.02 mm, f/2.9 to 5.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d13, d17
    1: (8.12, 2.9, 15.06, 5.72, 2.92, 0.578402),
    2: (13.7, 3.8, 6.85, 11.69, 2.24, 0.584991),
    3: (23.02, 5.4, 1.92, 20.48, 1.3, 0.564133),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.245e-05, -1.0367e-07, 6.403e-08, 7.0446e-10),
    4: (0.0, -1.8928e-04, -9.7631e-08, 4.2668e-08, 3.1779e-10),
    6: (0.0, -4.0392e-04, 7.0682e-06, -8.2483e-07, 0.0),
    7: (0.0, 9.3358e-05, 9.8647e-06, -7.8819e-07, 0.0),
    11: (0.0, -9.6521e-05, 3.2744e-06, -5.2019e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d13, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (1175.1, 0.7, (1.883, 40.8)),  # 1
        (8.271, 2.0, None),
        (19.124, 1.85, (1.83291, 24.1)),
        (-1033.468, d4, None),
        (INF, 0.6, None),  # 5: stop
        (6.667, 1.85, (1.69007, 53)),
        (-27.968, 0.1, None),
        (10.459, 1.81, (1.7725, 49.6)),
        (-8.196, 1.13, (1.8061, 33.3)),
        (4.135, d10, None),  # 10
        (35.035, 2.4, (1.688, 55.8)),
        (-13.762, 0.9, (1.6727, 32.1)),
        (-21.525, d13, None),
        (INF, 0.9, (1.51633, 64.1)),
        (INF, 0.51, None),  # 15
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7460312B2/table-4")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
