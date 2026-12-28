"""US10095011B2/table-25: zoom lens, 16 elements, 16.46 to 48.83 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d22, d29
    1: (16.46, 2.9, 42.0, 2.705, 18.415, 5.4, 37.999279),
    2: (28.0, 2.9, 26.7, 15.344, 8.171, 2.706, 50.329013),
    3: (48.83, 2.9, 16.0, 31.455, 1.949, 1.328, 63.793209),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.497e-05, -2.589e-08, 2.711e-11, 6.306e-15),
    20: (0.0, -7.6e-06, -2.893e-08, -1.241e-11, -2.149e-14),
    28: (0.0, -2.06e-05, -2.998e-08, 9.527e-11, 0.0),
    29: (0.0, -1.301e-06, -1.052e-08, 1.135e-10, 0.0),
}  # fmt: skip


def rows(d5, d15, d22, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (165.5, 1.8, (1.84666, 23.8)),  # 1
        (73.519, 8.462, (1.72916, 54.7)),
        (304.903, 0.2, None),
        (60.688, 5.923, (1.7725, 49.6)),
        (161.892, d5, None),  # 5
        (86.058, 0.1, (1.52972, 42.7)),
        (58.801, 1.3, (1.883, 40.8)),
        (14.57, 9.529, None),
        (-38.221, 1.1, (1.83481, 42.7)),
        (55.568, 0.409, None),  # 10
        (38.746, 4.172, (1.6727, 32.1)),
        (-36.033, 1.772, None),
        (-22.626, 1.2, (1.7725, 49.6)),
        (47.795, 3.389, (1.84666, 23.8)),
        (-59.998, d15, None),  # 15
        (INF, 1.5, None),  # 16: stop
        (49.468, 4.476, (1.497, 81.6)),
        (-64.113, 2.929, None),
        (33.222, 6.545, (1.59522, 67.7)),
        (-68.705, 3.78, None),  # 20
        (-22.884, 2.166, (1.883, 40.8)),
        (2043.815, d22, None),
        (52.417, 5.595, (1.497, 81.6)),
        (-33.69, 0.63, None),
        (-465.995, 1.2, (1.80518, 25.4)),  # 25
        (64.554, 6.002, (1.497, 81.6)),
        (-56.912, 0.3, None),
        (-280.996, 4.563, (1.51633, 64.1)),
        (-52.84, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10095011B2/table-25")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
