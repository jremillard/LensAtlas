"""US8164674B2/example-5: zoom lens, 9 elements, 5.042 to 48.609 mm, f/2.91 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16, d20
    1: (5.04205, 2.90925, 40.35, 0.3, 13.59226, 2.1643, 3.39705, 0.38638),
    2: (15.62604, 5.05429, None, 7.93153, 6.47536, 12.54888, 1.28671, 0.41495),
    3: (48.60895, 6.0, None, 19.58684, 0.2104, 16.67265, 2.48187, 0.42959),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 2.4255e-05, -1.6024e-07, 1.0292e-08, 0.0, 0.0),
    3: (0.0, 7.0692e-06, -7.0296e-11, 2.8247e-10, -3.3634e-12, 0.0),
    4: (0.0, -2.2158e-04, 1.5111e-05, -7.2165e-07, 1.5107e-08, -1.26e-10),
    5: (0.0, 1.709e-05, 1.7653e-05, -1.7011e-07, 1.7201e-09, -1.1848e-09),
    8: (0.0, -3.9027e-04, -4.2746e-06, -2.0925e-07, 1.1892e-08, 2.1801e-10),
    10: (0.0, -3.4649e-04, 2.1064e-05, 1.581e-09, 7.0622e-07, -5.8766e-09),
    11: (0.0, 1.0885e-03, 6.2072e-05, -1.04e-07, 1.5818e-06, -2.9358e-08),
    15: (0.2108, 2.3022e-04, -4.0382e-06, -1.795e-07, 0.0, 0.0),
    16: (-12.6934, 4.3373e-06, -1.5709e-05, 8.3094e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (38.8392, 3.8776, (1.7432, 49.34)),  # 1
        (-30.5816, 0.1003, (1.63399, 23.39)),
        (-167.1533, d3, None),
        (329.0172, 0.8, (1.85135, 40.1)),
        (6.5764, 2.779, None),  # 5
        (-97.9563, 1.3767, (1.94595, 17.98)),
        (-14.3002, 0.7, (1.7432, 49.34)),
        (118.7316, d8, None),
        (INF, 0.0, None),  # 9: stop
        (4.746, 2.3447, (1.59201, 67.02)),  # 10
        (-22.1152, 0.101, None),
        (6.4846, 1.666, (1.497, 81.54)),
        (-6.8683, 0.5715, (1.62004, 36.26)),
        (3.2402, d14, None),
        (21.916, 2.9514, (1.52542, 55.78)),  # 15
        (-13.2543, d16, None),
        (INF, 0.4, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8164674B2/example-5")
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
