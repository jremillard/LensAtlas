"""US8351130B2/embodiment-6: zoom lens, 9 elements, 4.95 to 28.61 mm, f/2.87 to 4.6. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d11, d18, d20
    1: (4.95, 2.87, 34.56, 0.7, 33.51, 12.02, 4.22, 12.33),
    2: (13.48, 4.51, 16.04, 8.84, 17.15, 1.69, 8.49, 19.14),
    3: (100.0, 5.73, 2.22, 41.68, 2.17, 2.69, 27.83, 16.43),
    4: (6.42, 3.32, 31.1, 1.52, 28.64, 7.3, 6.14, 13.18),
    5: (28.61, 4.6, 7.71, 23.19, 6.4, 5.19, 11.75, 24.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-0.301923, -1.71502e-06, 4.11023e-09, 1.59127e-11),
    4: (-10.2007, 8.4245e-09, 9.20998e-09, 3.98408e-13),
    12: (-1.34167, 9.53786e-05, -2.44674e-08, 4.22721e-09),
    13: (1036.31, 3.34184e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d11, d18, d20):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (69.574, 1.1, (1.8061, 33.3)),  # 1
        (40.349, 0.2, None),
        (26.709, 5.5, (1.497, 81.5)),
        (-84.904, d4, None),
        (108.417, 1.0, (1.883, 40.8)),  # 5
        (8.202, 4.0, None),
        (-36.778, 0.7, (1.883, 40.8)),
        (39.577, 0.2, None),
        (16.659, 2.0, (1.94595, 18)),
        (88.16, d10, None),  # 10
        (INF, d11, None),  # 11: stop
        (9.278, 3.0, (1.58313, 59.4)),
        (-287.912, 1.7, None),
        (20.285, 0.7, (1.84666, 23.9)),
        (9.101, 1.0, None),  # 15
        (-1903.336, 2.0, (1.48749, 70.2)),
        (-19.642, 0.3, None),
        (INF, d18, None),
        (20.56, 2.0, (1.48749, 70.2)),
        (154.16, d20, None),  # 20
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8351130B2/embodiment-6")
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
