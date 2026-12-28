"""US11703669B2/example-7: zoom lens, 15 elements, 4.79 to 296.57 mm, f/1.89 to 7.46. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d11, d18, d19, d24, d27
    1: (4.79, 1.89, 33.76, 1.0, 43.24, 5.8, 14.41, 14.44),
    2: (16.93, 2.52, 10.7, 22.12, 22.12, 0.2, 11.77, 22.68),
    3: (296.57, 7.46, 0.62, 43.24, 1.0, 0.2, 33.45, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 7.53281e-05, -5.65843e-07, 1.74803e-09),
    13: (0.0, 6.35771e-05, 4.80151e-07, -6.23457e-09),
    20: (0.0, -1.35134e-05, 4.66395e-07, -7.5921e-09),
    21: (0.0, 4.9962e-06, 4.83769e-07, -7.98175e-09),
    27: (0.0, 3.29779e-05, 1.03803e-07, -1.37418e-09),
}  # fmt: skip


def rows(d11, d18, d19, d24, d27):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (80.262, 1.5, (1.90366, 31.3)),  # 1
        (46.766, 7.97, (1.437, 95.1)),
        (-1012.656, 0.1, None),
        (43.721, 1.11, (1.92286, 18.9)),
        (48.992, 0.1, None),  # 5
        (45.303, 5.38, (1.437, 95.1)),
        (241.89, 0.1, None),
        (34.092, 0.87, (1.90525, 35)),
        (27.95, 0.39, None),
        (29.061, 4.67, (1.437, 95.1)),  # 10
        (74.549, d11, None),
        (181.677, 1.0, (1.8061, 40.7)),
        (8.33, 3.66, None),
        (-74.86, 0.9, (1.883, 40.8)),
        (7.521, 3.08, (1.7552, 27.5)),  # 15
        (16.734, 0.68, None),
        (13.835, 2.21, (1.92286, 18.9)),
        (37.868, d18, None),
        (INF, d19, None),  # 19: stop
        (27.564, 2.55, (1.62263, 58.2)),  # 20
        (-47.592, 1.0, None),
        (45.527, 2.99, (1.497, 81.5)),
        (-27.754, 0.73, (1.60342, 38)),
        (30.453, d24, None),
        (20.583, 0.64, (1.7552, 27.5)),  # 25
        (14.624, 5.47, (1.4971, 81.6)),
        (-26.636, d27, None),
        (INF, 1.05, (1.51633, 64.1)),
        (INF, 3.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11703669B2/example-7")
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
