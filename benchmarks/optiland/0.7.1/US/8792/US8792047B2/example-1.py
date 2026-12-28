"""US8792047B2/example-1: zoom lens, 13 elements, 4.42 to 210 mm, f/3.5 to 6.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d20, d22, d25
    1: (4.42, 3.5, 37.01, 0.75, 36.13, 9.95, 1.78, 4.83, 9.91),
    2: (14.21, 4.71, 15.25, 16.57, 14.08, 3.01, 4.91, 4.88, 18.3),
    3: (210.0, 6.69, 1.06, 61.72, 1.05, 0.35, 8.04, 25.25, 8.47),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.270434, -5.69285e-05, -5.23498e-08, -8.93644e-10),
    14: (0.0, 2.46102e-05, 1.7329e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d20, d22, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (90.708, 1.45, (1.91082, 35.3)),  # 1
        (49.795, 5.25, (1.497, 81.5)),
        (-190.397, 0.05, None),
        (41.126, 3.3, (1.497, 81.5)),
        (123.046, d5, None),  # 5
        (179.721, 0.75, (1.83481, 42.7)),
        (8.496, 5.18, None),
        (-31.844, 0.6, (1.7725, 49.6)),
        (31.844, 0.16, None),
        (17.277, 1.95, (1.95906, 17.5)),  # 10
        (59.314, d11, None),
        (INF, d12, None),  # 12: stop
        (10.093, 2.7, (1.55332, 71.7)),
        (-160.645, 2.04, None),
        (28.628, 0.6, (1.804, 46.6)),  # 15
        (10.527, 0.35, None),
        (15.21, 0.6, (2.001, 29.1)),
        (10.945, 2.4, (1.497, 81.5)),
        (-25.732, 1.07, None),
        (INF, d20, None),  # 20
        (115.143, 0.7, (1.48749, 70.2)),
        (24.705, d22, None),
        (25.06, 2.2, (1.883, 40.8)),
        (-25.06, 0.5, (2.00069, 25.5)),
        (-2946.068, d25, None),  # 25
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8792047B2/example-1")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
