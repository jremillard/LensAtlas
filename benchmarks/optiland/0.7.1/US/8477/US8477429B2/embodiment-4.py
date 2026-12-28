"""US8477429B2/embodiment-4: zoom lens, 21 elements, 9.5 to 185.25 mm, f/1.85 to 2.85. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d7, d15, d18
    1: (9.5, 1.85, 30.07, 0.65, 53.75, 5.1),
    2: (38.86, 1.8, 8.06, 35.96, 13.38, 10.15),
    3: (185.25, 2.85, 1.7, 52.03, 6.32, 1.15),
    4: (91.49, 1.8, 3.44, 46.91, 3.88, 8.71),
    5: (185.25, 2.85, 1.7, 52.03, 6.32, 1.15),
}


def rows(d7, d15, d18):
    """Surfaces 1 to 41: radius, thickness, (index, Abbe number)."""
    return [
        (600.261, 2.2, (1.7552, 27.5)),  # 1
        (81.461, 11.42, (1.497, 81.6)),
        (-290.956, 7.63, None),
        (86.701, 7.86, (1.62041, 60.3)),
        (3044.71, 0.15, None),  # 5
        (66.016, 6.01, (1.72916, 54.7)),
        (145.708, d7, None),
        (111.445, 0.8, (1.883, 40.8)),
        (16.812, 4.65, None),
        (-47.842, 0.7, (1.816, 46.6)),  # 10
        (33.779, 2.24, None),
        (28.944, 5.2, (1.80518, 25.4)),
        (-29.192, 0.54, None),
        (-24.664, 0.7, (1.788, 47.4)),
        (132.572, d15, None),  # 15
        (-28.806, 0.75, (1.7432, 49.3)),
        (37.218, 3.81, (1.84666, 23.9)),
        (449.023, d18, None),
        (INF, 1.8, None),  # 19: stop
        (-152.008, 2.79, (1.72342, 38)),  # 20
        (-55.371, 0.2, None),
        (145.534, 5.21, (1.51112, 60.5)),
        (-45.58, 0.2, None),
        (36.268, 7.83, (1.48749, 70.2)),
        (-38.673, 0.6, None),  # 25
        (-37.081, 1.66, (1.801, 35)),
        (190.72, 31.0, None),
        (43.294, 7.08, (1.50137, 56.4)),
        (-51.666, 0.2, None),
        (-92.25, 1.4, (1.834, 37.2)),  # 30
        (23.28, 1.8, (1.69591, 17.7)),
        (26.169, 7.58, (1.50137, 56.4)),
        (-82.473, 0.2, None),
        (60.336, 6.63, (1.51633, 64.2)),
        (-37.605, 1.4, (1.804, 46.6)),  # 35
        (7532.698, 0.3, None),
        (51.262, 5.08, (1.50137, 56.4)),
        (-98.545, 5.0, None),
        (INF, 30.0, (1.60342, 38)),
        (INF, 16.2, (1.51633, 64.2)),  # 40
        (INF, 10.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8477429B2/embodiment-4")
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
    # From surface 38, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[37:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
