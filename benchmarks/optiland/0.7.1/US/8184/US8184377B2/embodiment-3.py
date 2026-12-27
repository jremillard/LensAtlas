"""US8184377B2/embodiment-3: zoom lens, 12 elements, 3.85 to 114.99 mm, f/2.87 to 5.76. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d18, d21, d23
    1: (3.85, 2.87, 45.7, 0.78, 37.08, 5.42, 1.95, 1.63, 7.81),
    2: (7.4, 3.78, None, 4.47, 21.57, 1.25, 2.03, 6.1, 9.55),
    3: (21.13, 4.65, None, 26.76, 7.65, 2.59, 2.03, 11.34, 15.37),
    4: (114.99, 5.76, None, 53.64, 1.59, 1.34, 2.06, 24.09, 8.61),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (-0.888155, -5.86626e-05, -2.32149e-07, -3.41828e-09),
    13: (-0.216367, -6.54315e-06, 2.96112e-07, -2.57814e-08),
    14: (-10.0023, 3.61034e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d18, d21, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (79.548, 1.4, (2.00069, 25.5)),  # 1
        (48.163, 4.93, (1.497, 81.5)),
        (46140.146, 0.15, None),
        (47.433, 3.21, (1.7725, 49.6)),
        (153.622, d5, None),  # 5
        (180.621, 1.1, (1.883, 40.8)),
        (9.363, 4.17, None),
        (77.921, 1.0, (1.8596, 40.4)),
        (10.888, 2.59, None),
        (18.975, 2.23, (1.94595, 18)),  # 10
        (105.9, d11, None),
        (INF, d12, None),  # 12: stop
        (7.739, 2.9, (1.58313, 59.4)),
        (19.349, 3.62, None),
        (16.658, 0.7, (1.80518, 25.4)),  # 15
        (7.512, 0.22, None),
        (8.191, 2.59, (1.48749, 70.2)),
        (-9.227, d18, None),
        (-7.147, 0.55, (1.7725, 49.6)),
        (-22.848, 1.0, (1.48749, 70.2)),  # 20
        (-16.607, d21, None),
        (29.15, 1.7, (1.48749, 70.2)),
        (-37.23, d23, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.8, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8184377B2/embodiment-3")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
