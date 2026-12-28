"""US9946054B2/example-1: zoom lens, 15 elements, 3.91 to 239.59 mm, f/3.5 to 6.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d21, d24, d27
    1: (3.91, 3.5, 39.07, 0.75, 33.13, 12.42, 2.1, 3.22, 9.0),
    2: (30.61, 5.7, 7.21, 42.64, 7.03, 5.29, 8.67, 13.51, 16.12),
    3: (239.59, 6.69, 0.93, 67.27, 0.63, 0.46, 14.85, 20.95, 7.47),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, -1.05773e-04, -2.88334e-06, -3.31303e-08),
    16: (0.0, 3.98179e-05, -3.82062e-06, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d21, d24, d27):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (92.694, 1.5, (1.91082, 35.3)),  # 1
        (51.88, 5.37, (1.497, 81.5)),
        (-352.628, 0.05, None),
        (47.383, 4.03, (1.497, 81.5)),
        (227.889, d5, None),  # 5
        (254.189, 0.7, (1.83481, 42.7)),
        (8.179, 3.9, None),
        (-69.344, 0.55, (1.804, 46.6)),
        (69.344, 1.35, None),
        (-26.448, 0.55, (1.83481, 42.7)),  # 10
        (124.436, 0.05, None),
        (24.466, 1.71, (1.95906, 17.5)),
        (-190.981, d13, None),
        (INF, d14, None),  # 14: stop
        (9.65, 2.85, (1.55332, 71.7)),  # 15
        (-59.993, 1.69, None),
        (28.17, 0.5, (1.7725, 49.6)),
        (9.203, 0.52, None),
        (12.064, 0.5, (1.80518, 25.4)),
        (8.364, 3.79, (1.497, 81.5)),  # 20
        (-22.277, d21, None),
        (-139.087, 0.35, (1.7725, 49.6)),
        (8.37, 1.36, (1.68893, 31.1)),
        (26.638, d24, None),
        (20.41, 2.76, (1.65844, 50.9)),  # 25
        (-19.71, 0.46, (1.95906, 17.5)),
        (-36.854, d27, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 1.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9946054B2/example-1")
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
