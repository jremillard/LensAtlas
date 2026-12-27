"""US8503093B2/example-4: zoom lens, 6 elements, 4.11 to 19.37 mm, f/2.84 to 7.32. Optiland 0.7.1.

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
    1: (4.11, 2.84, 40.01, 11.899, 3.546, 1.508),
    2: (8.92, 4.25, None, 4.311, 8.01, 1.689),
    3: (19.37, 7.32, None, 0.809, 18.161, 2.099),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (2.7505, -5.23556e-04, -6.38822e-05, 4.09147e-06, 8.3449e-08),
    4: (0.0, -8.82339e-04, -2.9772e-05, 2.56702e-06, 1.00043e-07),
    6: (-0.7502, -1.27311e-04, 0.0, 0.0, 0.0),
    7: (-10.5626, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 8.20445e-04, -3.35483e-05, 1.10407e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-88.0628, 0.6, (1.755, 52.34)),  # 1
        (4.5071, 1.1, None),
        (8.3914, 1.9, (1.6074, 27)),
        (48.1025, d4, None),
        (INF, -0.2, None),  # 5: stop
        (4.994, 1.45, (1.59252, 67.87)),
        (-12.2866, 0.1, None),
        (4.1282, 1.3, (1.804, 46.6)),
        (47.5532, 0.4, (1.90366, 31.27)),
        (2.5782, d10, None),  # 10
        (-109.7494, 1.7, (1.53153, 55.95)),
        (-7.7569, d12, None),
        (INF, 0.21, (1.5168, 63.88)),
        (INF, 0.3, None),
        (INF, 0.5, (1.5168, 63.88)),  # 15
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8503093B2/example-4")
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
