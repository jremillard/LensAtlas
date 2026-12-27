"""US7764444B2/example-8: zoom lens, 5 elements, 5.77 to 22.2 mm, f/3.02 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (5.77, 3.02, 38.215, 20.42, 3.62, 3.2),
    2: (11.0, 4.05, None, 8.95, 3.61, 7.18),
    3: (22.2, 6.0, None, 1.69, 15.88, 3.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.975, 3.12809e-05, 7.45185e-07, -9.67384e-08, 1.05534e-09),
    6: (-0.332, 3.75509e-04, 2.6162e-05, 1.57443e-06, -4.77563e-08),
    9: (0.0, 2.43963e-03, 2.03393e-04, -8.51602e-06, 4.2964e-06),
    11: (0.0, 6.21311e-05, -1.47297e-05, 6.185e-07, 0.0),
    12: (0.0, 4.22943e-04, -9.20454e-05, 7.23541e-06, -2.27064e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-33.324, 0.5, (1.834, 37.16)),  # 1
        (5.628, 1.42, None),
        (11.062, 2.0, (2.00069, 25.46)),
        (100.197, d4, None),
        (INF, -0.51, None),  # 5: stop
        (4.058, 4.19, (1.53113, 55.3)),
        (-7.954, 0.1, None),
        (-9.435, 0.7, (2.00069, 25.46)),
        (48.207, 0.46, None),
        (INF, d10, None),  # 10
        (34.528, 2.44, (1.53113, 55.3)),
        (19.639, d12, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 15
        (INF, 0.45, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7764444B2/example-8")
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
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
