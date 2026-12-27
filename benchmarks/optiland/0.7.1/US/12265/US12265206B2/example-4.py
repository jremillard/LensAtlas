"""US12265206B2/example-4: zoom lens, 11 elements, 4.6 to 20.7 mm, f/2.15 to 4.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d21
    1: (4.6, 2.15, 49.7, 13.96, 2.76),
    2: (12.65, 3.44, None, 2.82, 9.59),
    3: (20.7, 4.75, None, 0.35, 16.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 1.11134e-04, 1.26081e-06, -1.14637e-08, 1.38765e-09),
    10: (0.0, -4.4134e-04, -1.37936e-05, -1.78258e-06, -1.74217e-10),
    11: (0.0, 7.93148e-05, 2.65801e-06, -2.77408e-06, 7.50166e-08),
}  # fmt: skip


def rows(d8, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (89.715, 0.7, (2.0509, 26.9)),  # 1
        (13.857, 0.3, None),
        (16.039, 0.5, (1.90043, 37.4)),
        (10.215, 1.45, (1.8061, 40.7)),
        (18.501, 2.6, None),  # 5
        (-9.702, 0.45, (1.497, 81.5)),
        (13.449, 1.42, (1.95906, 17.5)),
        (54.21, d8, None),
        (INF, 0.3, None),  # 9: stop
        (9.414, 1.7, (1.55332, 71.7)),  # 10
        (41.607, 0.15, None),
        (8.424, 3.56, (1.497, 81.5)),
        (-8.698, 0.32, None),
        (-26.122, 0.45, (1.95906, 17.5)),
        (59.765, 2.15, None),  # 15
        (16.616, 2.57, (1.8, 29.8)),
        (-37.428, 0.91, None),
        (-5.269, 0.45, (1.90366, 31.3)),
        (-12.264, 0.4, None),
        (24.204, 0.95, (1.95906, 17.5)),  # 20
        (32.823, d21, None),
        (INF, 0.5, (1.52, 61.4)),
        (INF, 0.45, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12265206B2/example-4")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
