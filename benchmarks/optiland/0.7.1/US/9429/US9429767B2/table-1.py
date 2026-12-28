"""US9429767B2/table-1: zoom lens, 10 elements, 4.15 to 19.5 mm, f/2.48 to 5.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d16, d20, d26
    1: (4.15, 2.48, 36.95, 13.682, 1.598, 1.5, 0.373121),
    2: (8.96, 3.96, 19.03, 6.762, 1.989, 8.03, 0.376392),
    3: (19.5, 5.85, 8.91, 0.4, 10.259, 6.122, 0.392669),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -5.91655e-04, 4.19242e-05, -9.44752e-07),
    2: (-0.7783, 1.59951e-04, 3.21429e-05, 4.33866e-06),
    7: (0.0, 1.49614e-03, -6.16539e-06, 1.72731e-06),
    8: (0.0, 9.64306e-04, -2.03742e-05, 1.21174e-06),
    10: (-1.6707, 6.76523e-04, -1.18495e-07, 0.0),
    11: (0.0, 6.45073e-04, -8.98571e-06, 0.0),
    19: (0.0, -1.68757e-04, -1.5403e-04, -2.92815e-06),
    20: (0.0, 2.10232e-04, -1.12353e-04, -4.61782e-06),
    21: (0.0, -2.13837e-04, 0.0, 0.0),
    22: (0.0, -7.27547e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d20, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (-187.912, 0.4, (1.4971, 81.6)),  # 1
        (4.834, 1.676, None),
        (INF, 4.0, (1.91082, 35.3)),
        (INF, 0.093, None),
        (-100.0, 0.967, (1.94594, 18)),  # 5
        (-19.84, 0.347, None),
        (-7.535, 0.6, (1.72903, 54)),
        (-18.248, d8, None),
        (INF, 0.0, None),  # 9: stop
        (5.626, 1.67, (1.59201, 67)),  # 10
        (-16.413, 0.1, None),
        (9.186, 1.349, (1.497, 81.6)),
        (-22.807, 0.904, (1.91082, 35.3)),
        (5.366, 0.574, None),
        (12.436, 1.307, (1.59349, 67)),  # 15
        (-9.816, d16, None),
        (-10.999, 0.649, (1.92286, 20.9)),
        (-7.194, 0.83, None),
        (-8.649, 0.5, (1.8208, 42.7)),
        (22.527, d20, None),  # 20
        (44.965, 1.462, (1.54358, 55.7)),
        (-10.407, 0.41, None),
        (INF, 4.6, (1.6968, 55.5)),
        (INF, 0.2, None),
        (INF, 0.21, (1.5168, 64.2)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9429767B2/table-1")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
