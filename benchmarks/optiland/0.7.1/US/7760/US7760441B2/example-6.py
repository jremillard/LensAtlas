"""US7760441B2/example-6: zoom lens, 8 elements, 5.07 to 24.56 mm, f/3.3 to 5.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d14, d16
    1: (5.07, 3.3, 40.96, 0.3, 11.0, 5.28, 2.59),
    2: (7.34, 3.68, 28.56, 2.05, 7.12, 5.31, 4.23),
    3: (10.99, 4.15, 19.18, 5.14, 4.79, 6.71, 5.08),
    4: (16.41, 4.83, 12.92, 8.11, 3.44, 10.5, 4.45),
    5: (24.56, 5.81, 8.775, 9.87, 1.8, 15.08, 4.64),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-60.536, -6.40505e-04, 3.95672e-05, -1.36935e-06),
    7: (0.0, -1.0356e-03, 3.59861e-05, -2.60735e-06),
    11: (-0.52, -4.04394e-04, -3.22695e-05, 0.0),
    12: (0.0, -3.22817e-04, 2.06984e-05, 0.0),
    14: (-0.84, 3.45125e-03, 1.54943e-04, 1.54344e-05),
}  # fmt: skip


def rows(d3, d9, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (20.184, 0.9, (1.84666, 23.78)),  # 1
        (14.448, 2.8, (1.72916, 54.68)),
        (1073.037, d3, None),
        (427.844, 0.8, (1.883, 40.76)),
        (4.572, 2.24, None),  # 5
        (-39.093, 0.5, (1.52542, 55.78)),
        (14.533, 0.1, None),
        (10.744, 1.27, (1.94595, 17.98)),
        (48.064, d9, None),
        (INF, -0.3, None),  # 10: stop
        (4.104, 2.18, (1.497, 81.61)),
        (-13.761, 0.1, None),
        (6.192, 1.22, (2.10225, 16.8)),
        (3.854, d14, None),
        (10.5, 1.8, (1.52542, 55.78)),  # 15
        (110.541, d16, None),
        (INF, 0.5, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7760441B2/example-6")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
