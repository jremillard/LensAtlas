"""US9599801B2/example-3: zoom lens, 20 elements, 10 to 15 mm, f/2.49 to 3.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d19, d22, d24, d26, d34
    1: (10.0, 2.49, 27.475, 0.467, 49.683, 3.736, 11.309),
    2: (11.5, 2.68, 18.461, 2.527, 45.429, 11.297, 14.956),
    3: (13.0, 2.88, 12.076, 3.754, 40.376, 18.404, 18.06),
    4: (15.0, 3.19, 5.609, 6.27, 31.5, 26.866, 22.425),
}


def rows(d19, d22, d24, d26, d34):
    """Surfaces 1 to 39: radius, thickness, (index, Abbe number)."""
    return [
        (60.534, 13.264, (1.6727, 32.1)),  # 1: stop
        (109.506, 0.281, None),
        (39.823, 2.428, (1.881, 40.14)),
        (23.858, 11.251, None),
        (51.311, 2.055, (1.91082, 35.25)),  # 5
        (23.193, 8.902, None),
        (INF, 1.728, (1.90366, 31.31)),
        (29.59, 8.58, None),
        (180.738, 1.868, (1.80518, 25.42)),
        (31.132, 12.732, (1.6134, 44.27)),  # 10
        (-39.253, 0.187, None),
        (292.389, 1.681, (1.6968, 55.53)),
        (71.606, 5.847, None),
        (-197.629, 11.699, (1.51742, 52.43)),
        (-30.337, 4.643, None),  # 15
        (-38.563, 4.255, (1.48749, 70.24)),
        (-28.837, 0.28, None),
        (-43.733, 1.354, (1.59282, 68.62)),
        (50.287, d19, None),
        (253.635, 1.541, (1.59282, 68.62)),  # 20
        (50.061, 5.203, (1.57501, 41.5)),
        (-103.255, d22, None),
        (54.499, 2.725, (1.6727, 32.1)),
        (164.33, d24, None),
        (62.236, 4.237, (1.48749, 70.24)),  # 25
        (-117.493, d26, None),
        (-123.922, 1.027, (1.83481, 42.72)),
        (22.714, 8.086, (1.48749, 70.24)),
        (-14.052, 0.022, None),
        (-14.089, 0.933, (1.804, 46.58)),  # 30
        (63.24, 4.534, (1.48749, 70.24)),
        (-29.381, 1.193, None),
        (184.669, 9.726, (1.497, 81.61)),
        (-24.834, d34, None),
        (102.308, 4.002, (1.497, 81.61)),  # 35
        (-89.83, 10.0, None),
        (INF, 36.5, (1.51633, 64.14)),
        (INF, 1.0, (1.50847, 61.19)),
        (INF, 7.486, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9599801B2/example-3")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 36, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[35:-1])
    )
print(json.dumps(out))
