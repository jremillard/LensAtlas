"""US9429767B2/table-41: zoom lens, 10 elements, 4.11 to 19.37 mm, f/2.48 to 6.03. Optiland 0.7.1.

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
    1: (4.11, 2.48, 37.17, 13.5, 2.067, 1.559, 0.368229),
    2: (8.96, 4.06, 19.21, 6.823, 1.768, 8.535, 0.36565),
    3: (19.37, 6.03, 8.78, 0.5, 8.758, 7.868, 0.371854),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -7.61269e-04, 3.89686e-05, -5.50013e-07),
    2: (-0.8638, -5.45865e-04, 4.18523e-05, 6.25047e-07),
    7: (0.0, 8.93254e-04, -1.03024e-05, 0.0),
    8: (0.0, 5.28302e-04, -2.27196e-05, 0.0),
    10: (-1.1952, 3.85536e-04, 6.58467e-06, 2.33672e-07),
    11: (0.0, 7.04323e-04, -3.18758e-06, 0.0),
    19: (0.0, -1.62345e-03, 6.39719e-05, 0.0),
    20: (0.0, -1.1442e-03, 7.65647e-05, 0.0),
    21: (0.0, 7.65337e-04, -1.84305e-04, -7.37579e-06),
    22: (0.0, 2.82047e-03, -3.20098e-04, 1.46908e-06),
}  # fmt: skip


def rows(d8, d16, d20, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (60.816, 0.4, (1.7725, 49.5)),  # 1
        (6.329, 1.4, None),
        (INF, 4.0, (1.91082, 35.3)),
        (INF, 0.489, None),
        (-9.525, 1.006, (1.94594, 18)),  # 5
        (-6.754, 0.292, None),
        (-5.263, 0.6, (1.7725, 49.5)),
        (-10.151, d8, None),
        (INF, 0.0, None),  # 9: stop
        (5.454, 1.929, (1.61881, 63.9)),  # 10
        (-13.804, 0.442, None),
        (19.601, 1.399, (1.497, 81.6)),
        (-15.449, 0.818, (1.91082, 35.3)),
        (4.652, 0.385, None),
        (5.91, 1.548, (1.59349, 67)),  # 15
        (-10.691, d16, None),
        (-16.746, 0.877, (1.78472, 25.7)),
        (-6.667, 0.414, None),
        (-7.634, 0.5, (1.8208, 42.7)),
        (17.66, d20, None),  # 20
        (-22.875, 1.395, (1.54358, 55.7)),
        (-7.437, 0.2, None),
        (INF, 4.0, (1.91082, 35.3)),
        (INF, 0.2, None),
        (INF, 0.21, (1.5168, 64.2)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9429767B2/table-41")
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
