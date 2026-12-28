"""US11150451B2/example-9: zoom lens, 16 elements, 51.25 to 243.75 mm, f/4.6 to 6.4. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d22, d26, d30
    1: (51.25, 4.6, 15.4, 2.0, 38.113, 16.656, 8.227, 14.321588),
    2: (150.0, 5.72, 5.2, 45.577, 17.247, 6.548, 18.336, 34.527556),
    3: (243.75, 6.4, 3.2, 56.263, 1.633, 2.584, 22.3, 50.041592),
}


def rows(d5, d11, d22, d26, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (1416.7912, 2.989, (1.58913, 61.2)),  # 1
        (-147.91784, 0.0, None),
        (61.00249, 2.0, (1.6727, 32.2)),
        (38.2226, 4.859, (1.5168, 63.9)),
        (119.1429, d5, None),  # 5
        (102.36977, 2.902, (1.84666, 23.8)),
        (-68.94932, 0.0, None),
        (-390.03851, 1.0, (1.83481, 42.7)),
        (50.57712, 2.261, None),
        (-32.76989, 1.0, (1.83481, 42.7)),  # 10
        (327.50948, d11, None),
        (INF, 1.5, None),  # 12: stop
        (63.22768, 4.29, (1.618, 63.3)),
        (-25.88397, 1.0, (1.85026, 32.4)),
        (-67.95813, 0.0, None),  # 15
        (23.41092, 2.701, (1.83481, 42.7)),
        (39.30737, 9.905, None),
        (5597.303, 1.0, (1.83481, 42.7)),
        (16.1284, 3.916, (1.49782, 82.6)),
        (-55.01811, 0.0, None),  # 20
        (93.69151, 2.031, (1.85026, 32.4)),
        (-181.95197, d22, None),
        (-55.96543, 2.264, (1.71736, 29.6)),
        (-23.93891, 1.325, None),
        (-26.15067, 1.0, (1.83481, 42.7)),  # 25
        (157.23705, d26, None),
        (-17.83804, 1.0, (1.49782, 82.6)),
        (-36.29943, 0.0, None),
        (-389.26337, 2.56, (1.85, 27)),
        (-56.49544, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11150451B2/example-9")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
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
