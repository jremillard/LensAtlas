"""US9453992B2/example-5: zoom lens, 17 elements, 3.71 to 315 mm, f/3.3 to 7.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d7, d15, d16, d26, d29
    1: (3.71, 3.3, 0.75, 32.25, 12.89, 4.22, 7.43),
    2: (36.83, 4.99, 45.29, 1.05, 5.37, 12.07, 29.03),
    3: (315.0, 7.5, 72.12, 0.28, 0.28, 37.62, 5.99),
}

ASPHERES = {  # surface: K, A4, A6
    17: (-1.07569, 2.92492e-05, -2.00935e-07),
    18: (0.0, 6.74353e-05, -5.86495e-07),
}  # fmt: skip


def rows(d7, d15, d16, d26, d29):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (132.837, 1.45, (1.883, 40.8)),  # 1
        (51.407, 5.2, (1.497, 81.5)),
        (675.039, 0.05, None),
        (56.369, 4.55, (1.48563, 85.2)),
        (350.249, 0.05, None),  # 5
        (71.536, 2.95, (1.59282, 68.6)),
        (227.523, d7, None),
        (154.193, 0.75, (1.883, 40.8)),
        (8.101, 3.7, None),
        (71.49, 0.6, (1.804, 46.6)),  # 10
        (20.523, 1.72, None),
        (-34.213, 0.6, (1.91082, 35.3)),
        (55.649, 0.1, None),
        (20.373, 2.0, (1.95906, 17.5)),
        (-177.406, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (10.761, 2.9, (1.55332, 71.7)),
        (1343.314, 0.94, None),
        (15.16, 0.6, (1.804, 46.6)),
        (10.507, 0.52, None),  # 20
        (16.852, 0.6, (2.0033, 28.3)),
        (10.656, 2.95, (1.497, 81.5)),
        (-16.918, 2.69, None),
        (228.68, 0.5, (1.7859, 44.2)),
        (11.0, 1.2, (1.69895, 30.1)),  # 25
        (21.159, d26, None),
        (24.6, 3.2, (1.51823, 58.9)),
        (-13.067, 0.5, (2.00069, 25.5)),
        (-19.215, d29, None),
        (-35.0, 1.0, (1.51633, 64.1)),  # 30
        (INF, 0.49, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9453992B2/example-5")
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
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
print(json.dumps(out))
