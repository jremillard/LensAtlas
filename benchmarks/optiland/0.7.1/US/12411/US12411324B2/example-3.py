"""US12411324B2/example-3: zoom lens, 16 elements, 11.33 to 23.28 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d10, d27
    1: (11.33, 4.12, 59.58, 22.38, 5.54),
    2: (16.19, 4.12, 52.36, 10.46, 14.61),
    3: (23.28, 4.12, 42.9, 2.0, 27.83),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.553262, -4.77532e-07, -1.10588e-08, 1.83751e-11, -1.16497e-13, 0.0),
    5: (0.0, 8.88984e-06, 7.13658e-09, -3.04399e-11, 0.0, 0.0),
    6: (1.23047, 1.72971e-05, 1.91288e-08, 1.94281e-10, 0.0, 0.0),
    27: (0.0, 2.82781e-05, 2.1594e-08, -4.36051e-10, 1.38022e-12, -1.58613e-14),
}  # fmt: skip


def rows(d10, d27):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (34.4, 3.5, (1.58313, 59.4)),  # 1
        (16.622, 10.11, None),
        (40.381, 2.3, (2.001, 29.1)),
        (17.403, 8.13, None),
        (90.7, 2.3, (1.58313, 59.4)),  # 5
        (27.05, 6.71, None),
        (-33.6, 1.2, (1.497, 81.5)),
        (35.822, 0.2, None),
        (30.64, 5.08, (1.78096, 31.2)),
        (-75.913, d10, None),  # 10
        (INF, 1.4, None),  # 11: stop
        (24.524, 1.0, (1.92286, 18.9)),
        (12.51, 4.95, (1.82301, 44)),
        (180.357, 2.32, None),
        (-59.078, 1.0, (1.8707, 40.7)),  # 15
        (13.098, 5.42, (1.8081, 22.8)),
        (-68.419, 3.22, None),
        (19.012, 1.2, (2.001, 29.1)),
        (16.008, 6.1, (1.497, 81.5)),
        (-25.44, 0.2, None),  # 20
        (-36.496, 1.1, (1.90043, 37.4)),
        (103.58, 0.2, None),
        (18.461, 1.5, (2.0509, 26.9)),
        (11.671, 10.18, (1.497, 81.5)),
        (-29.723, 0.91, None),  # 25
        (-24.961, 1.5, (1.854, 40.4)),
        (-72.116, d27, None),
        (-264.561, 4.01, (1.48749, 70.2)),
        (-55.806, 16.34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12411324B2/example-3")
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
