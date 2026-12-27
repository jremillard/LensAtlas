"""US8243183B2/example-1: zoom lens, 11 elements, 5.07 to 23.87 mm, f/3.55 to 4.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d11, d12, d20, d22
    1: (5.07, 3.55, 40.005, 1.05, 8.89, 8.07, 2.79, 2.89),
    2: (11.7, 4.79, None, 6.71, 3.23, 5.24, 6.41, 2.1),
    3: (23.87, 4.99, None, 8.94, 1.0, 0.2, 11.35, 2.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (1.767, -7.62972e-05, -1.45912e-07, 1.36771e-08, -7.10334e-10),
    6: (-0.001, 6.47167e-05, -3.27416e-07, 3.39234e-08, -9.15762e-10),
    7: (1.685, -1.86967e-04, 1.47855e-05, 5.35537e-07, -4.72659e-08),
    8: (-26.417, -3.24933e-04, 1.05786e-05, 1.45228e-06, -9.89021e-08),
    13: (-0.124, -2.47143e-04, 3.89617e-06, 6.27059e-07, 0.0),
    14: (-2.241, 5.25271e-04, -3.92304e-07, 1.1313e-06, 0.0),
}  # fmt: skip


def rows(d6, d11, d12, d20, d22):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (34.036, 0.6, (2.00069, 25.46)),  # 1
        (8.285, 2.8, None),
        (INF, 8.2, (1.84666, 23.78)),
        (INF, 0.2, None),
        (19.721, 2.67, (1.6779, 55.34)),  # 5
        (-11.961, d6, None),
        (-13.348, 0.48, (1.83481, 42.71)),
        (30.127, 0.26, None),
        (236.009, 1.43, (1.92286, 20.88)),
        (-10.916, 0.49, (1.883, 40.76)),  # 10
        (55.545, d11, None),
        (INF, d12, None),  # 12: stop
        (6.859, 3.1, (1.51633, 64.14)),
        (-15.973, 0.1, None),
        (12.088, 2.8, (1.497, 81.54)),  # 15
        (-7.603, 0.5, (1.7859, 44.2)),
        (-12.027, 0.1, None),
        (15.613, 2.0, (1.76182, 26.52)),
        (-7.144, 0.48, (2.00069, 25.46)),
        (4.4, d20, None),  # 20
        (-34.162, 1.64, (1.51633, 64.14)),
        (-9.256, d22, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8243183B2/example-1")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
