"""US8873169B2/embodiment-5: zoom lens, 9 elements, 5.09 to 58.8 mm, f/3.2 to 6.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d7, d14, d16, d18
    1: (5.09, 3.2, 37.73, 1.27, 15.42, 1.0, 1.0, 6.77),
    2: (17.77, 4.47, None, 12.62, 3.68, 3.61, 1.82, 10.37),
    3: (58.8, 6.08, None, 24.23, 0.47, 5.24, 13.79, 3.03),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-2317.82, -7.48176e-06, 1.43382e-07, -1.14768e-09, 4.1883e-12),
    4: (-12.7771, -1.38478e-04, 1.07097e-05, -3.77843e-07, 5.62577e-09),
    5: (-0.82349, -1.31358e-04, 2.49428e-05, -1.61602e-06, 4.55722e-08),
    8: (-1.16477, 8.23813e-05, 2.64768e-05, 8.50599e-07, -1.76514e-07),
    9: (-258.023, -1.68966e-04, 6.95357e-05, -3.70661e-06, 4.34102e-08),
    17: (-0.312321, 1.21432e-05, 1.76279e-06, -1.06415e-07, 2.83861e-09),
}  # fmt: skip


def rows(d3, d7, d14, d16, d18):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (21.898, 0.8, (1.95906, 17.5)),  # 1
        (18.547, 3.5, (1.55332, 71.7)),
        (-263.839, d3, None),
        (-23.566, 0.7, (1.85135, 40.1)),
        (4.918, 2.5, None),  # 5
        (10.464, 1.2, (1.95906, 17.5)),
        (22.589, d7, None),
        (6.926, 1.2, (1.58313, 59.4)),
        (-42.542, 0.92, None),
        (INF, 1.48, None),  # 10: stop
        (10.653, 0.5, (1.92286, 18.9)),
        (6.149, 0.54, None),
        (2965.009, 1.2, (1.60311, 60.6)),
        (-9.215, d14, None),
        (-65.344, 0.5, (1.883, 40.8)),  # 15
        (30.514, d16, None),
        (11.25, 1.9, (1.55332, 71.7)),
        (458.109, d18, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.9, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8873169B2/embodiment-5")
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
