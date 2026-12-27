"""US8537268B2/embodiment-17: zoom lens, 10 elements, 5.27 to 12.372 mm, f/2.07 to 2.8. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d4, d8, d15, d17, d19
    1: (5.2702, 2.07005, 45.6031, 22.2482, 4.4534, 4.2945, 4.5107, 0.882233),
    2: (8.0448, 2.36326, None, 9.506, 4.0835, 5.2505, 6.1332, 0.878379),
    3: (12.3723, 2.7978, None, 1.5, 3.0, 6.7554, 8.8215, 0.868602),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.78338, 3.52348e-04, -7.13864e-07, 9.88809e-09, -1.11865e-11, 2.49552e-19),
    5: (3.14316, -2.72012e-04, -8.681e-06, 2.11725e-07, -1.27938e-08, -7.28067e-20),
    10: (-0.183073, -1.93865e-04, 3.83726e-06, -3.04057e-07, 7.83423e-09, 0.0),
    17: (0.0, 2.42821e-05, 4.32043e-06, -8.91145e-07, 5.93876e-08, -1.4695e-09),
}  # fmt: skip


def rows(d4, d8, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (56.59, 2.3, (1.8047, 41)),  # 1
        (7.759, 4.68, None),
        (12.815, 2.0, (1.94595, 18)),
        (17.026, d4, None),
        (11.648, 1.633, (1.80359, 40.8)),  # 5
        (73.63, 0.005, (1.56732, 42.8)),
        (73.63, 0.5, (1.8061, 33.3)),
        (13.646, d8, None),
        (INF, 0.3, None),  # 9: stop
        (10.831, 3.0, (1.68863, 52.8)),  # 10
        (-35.957, 0.542, None),
        (11.803, 1.647, (1.83481, 42.7)),
        (-16.168, 0.005, (1.56732, 42.8)),
        (-16.168, 0.748, (1.7552, 27.5)),
        (5.963, d15, None),  # 15
        (16.814, 1.333, (1.60602, 57.4)),
        (-72.794, d17, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8537268B2/embodiment-17")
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
