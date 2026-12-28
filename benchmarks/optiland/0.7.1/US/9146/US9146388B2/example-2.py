"""US9146388B2/example-2: zoom lens, 14 elements, 4.4 to 150 mm, f/1.8 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d7, d13, d20, d23
    1: (4.4, 1.8, 34.26, 0.6, 46.98, 2.16, 2.01),
    2: (31.61, 2.8, 5.42, 28.53, 14.43, 5.93, 2.86),
    3: (150.0, 4.8, 1.15, 40.49, 1.6, 0.99, 8.66),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-0.234771, 4.48906e-06, 8.67393e-08, 3.21744e-09),
    16: (0.0, 1.16343e-04, -5.93189e-07, 0.0),
    20: (-8.36369, 4.90643e-05, 1.58999e-06, 0.0),
}  # fmt: skip


def rows(d7, d13, d20, d23):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (49.367, 1.2, (1.86451, 24.3)),  # 1
        (35.923, 3.85, (1.497, 81.5)),
        (249.645, 0.15, None),
        (53.7, 2.23, (1.497, 81.5)),
        (238.303, 0.15, None),  # 5
        (41.982, 1.63, (1.59522, 67.7)),
        (71.311, d7, None),
        (38.714, 0.3, (2.06342, 26.7)),
        (7.842, 4.62, None),
        (-21.532, 0.3, (1.60311, 60.6)),  # 10
        (20.107, 0.2, None),
        (15.259, 1.46, (2.15132, 14.3)),
        (43.292, d13, None),
        (INF, 1.0, None),  # 14: stop
        (8.898, 4.52, (1.7725, 49.5)),  # 15
        (65.952, 0.15, None),
        (19.398, 0.6, (1.84666, 23.9)),
        (6.614, 1.1, None),
        (8.328, 3.39, (1.55332, 71.7)),
        (-23.244, d20, None),  # 20
        (-57.962, 1.1, (1.95906, 17.5)),
        (-11.827, 0.4, (1.83481, 42.7)),
        (10.177, d23, None),
        (INF, 8.5, (1.90366, 31.3)),
        (INF, 1.5, None),  # 25
        (17.17, 2.79, (1.59522, 67.7)),
        (-7.707, 0.4, (1.92286, 18.9)),
        (-12.647, 4.97, None),
        (INF, 1.44, (1.51633, 64.1)),
        (INF, 0.5, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9146388B2/example-2")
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
