"""US11698517B2/table-7: zoom lens, 21 elements, 103 to 170.29 mm, f/4.6 to 5.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21

POSITIONS = {  # focal length, F-number, half field, object distance, d6, d15, d20, d21, d24, d31, d37, d39, d41
    1: (103.0, 4.6, 11.7, INF, 1.5, 36.337, 1.61, 7.6, 19.569, 13.466, 15.115, 53.317, 0.997842),
    2: (
        200.0,
        4.6,
        5.9,
        INF,
        67.152,
        18.658,
        22.809,
        9.497,
        14.153,
        10.673,
        17.908,
        53.318,
        1.003537,
    ),
    3: (388.0, 5.7, 3.1, INF, 107.506, 1.4, 11.0, 48.216, 4.5, 1.35, 27.231, 53.318, 1.01692),
    4: (
        91.35,
        4.8,
        11.7,
        665.09,
        1.5,
        36.337,
        1.61,
        4.713,
        22.456,
        16.295,
        12.286,
        53.317,
        0.995973,
    ),
    5: (
        141.08,
        5.0,
        5.9,
        599.43,
        67.152,
        18.658,
        22.809,
        8.62,
        15.03,
        19.536,
        9.046,
        53.318,
        0.997093,
    ),
    6: (
        170.29,
        5.2,
        3.5,
        559.08,
        107.506,
        1.4,
        11.0,
        40.077,
        12.64,
        25.766,
        2.815,
        53.318,
        1.000328,
    ),
}


def rows(d6, d15, d20, d21, d24, d31, d37, d39, d41):
    """Surfaces 1 to 41: radius, thickness, (index, Abbe number)."""
    return [
        (184.448, 5.0, (1.62299, 58.2)),  # 1
        (1215.181, 0.15, None),
        (155.193, 2.7, (1.65412, 39.7)),
        (83.735, 0.11, None),
        (83.943, 9.28, (1.43875, 95)),  # 5
        (1729.28, d6, None),
        (1702.867, 1.0, (1.7859, 44.2)),
        (72.81, 1.8, None),
        (80.046, 4.0, (1.76385, 48.5)),
        (-249.575, 2.22, None),  # 10
        (-2870.919, 1.55, (1.6516, 58.5)),
        (66.949, 5.4, None),
        (-67.143, 1.55, (1.618, 63.4)),
        (83.339, 3.0, (1.85478, 24.8)),
        (674.893, d15, None),  # 15
        (416.366, 5.44, (1.43387, 95.2)),
        (-67.052, 0.18, None),
        (79.949, 5.97, (1.497, 81.6)),
        (-76.526, 1.6, (1.90366, 31.3)),
        (-262.745, d20, None),  # 20
        (INF, d21, None),  # 21: stop
        (-50.524, 1.4, (1.5927, 35.3)),
        (36.748, 4.87, (1.74077, 27.8)),
        (-144.274, d24, None),
        (4801.275, 3.22, (1.59551, 39.2)),  # 25
        (-59.605, 0.16, None),
        (215.865, 4.74, (1.497, 81.6)),
        (-35.438, 1.4, (1.84666, 23.8)),
        (-137.919, 0.15, None),
        (72.012, 2.93, (1.90043, 37.4)),  # 30
        (220.196, d31, None),
        (176.254, 1.2, (1.804, 46.5)),
        (39.636, 4.08, None),
        (337.79, 3.16, (1.85025, 30)),
        (-40.505, 1.33, None),  # 35
        (-37.191, 1.2, (1.755, 52.3)),
        (55.973, d37, None),
        (172.69, 3.11, (1.64, 60.1)),
        (-205.474, d39, None),
        (INF, 1.5, (1.51633, 64.1)),  # 40
        (INF, d41, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US11698517B2/table-7")
    lens.surfaces.add(index=0, thickness=distance)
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
for position, (focal, f_number, angle, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle, distance=distance)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 39, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(build(table, focal / f_number, 0.0)) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[38:-1])
    )
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
