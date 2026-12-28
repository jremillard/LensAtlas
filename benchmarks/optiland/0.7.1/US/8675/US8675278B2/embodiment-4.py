"""US8675278B2/embodiment-4: zoom lens, 11 elements, 4.55 to 81 mm, f/3.6 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d18, d22, d26
    1: (4.55, 3.6, 43.9, 0.411, 16.092, 6.054, 3.621, 0.59328),
    2: (19.0, 5.0, 11.4, 15.525, 5.568, 9.728, 8.974, 0.596906),
    3: (81.0, 6.0, 2.9, 27.677, 0.9, 18.899, 2.381, 0.605283),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 6.047e-05, -3.864e-06, 2.593e-08, 0.0),
    11: (0.0, -2.791e-04, -3.907e-05, 2.124e-06, -3.542e-08),
    12: (0.0, -1.49e-04, -4.416e-05, 2.706e-06, -5.9e-08),
    14: (-1.0, -2.402e-06, 6.571e-06, 1.235e-06, -1.932e-07),
    15: (0.0, 2.516e-04, 2.655e-05, -2.084e-06, 0.0),
    19: (0.0, -2.113e-04, 4.6e-05, -3.84e-06, 8.524e-08),
    20: (0.0, 2.789e-03, -1.753e-04, 1.696e-06, 6.986e-08),
    21: (0.0, 2.649e-03, -1.939e-04, 4.541e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d18, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (34.694, 0.9, (2.00069, 25.5)),  # 1
        (25.793, 0.19, None),
        (26.182, 3.385, (1.4586, 90.2)),
        (-497.744, 0.1, None),
        (27.942, 2.258, (1.59282, 68.6)),  # 5
        (104.78, d6, None),
        (46.389, 0.7, (1.85135, 40.1)),
        (5.509, 2.609, None),
        (-18.124, 0.7, (1.755, 52.3)),
        (12.195, 0.1, None),  # 10
        (9.172, 1.447, (2.00272, 19.3)),
        (34.882, d12, None),
        (INF, 0.6, None),  # 13: stop
        (5.498, 2.13, (1.497, 81.6)),
        (-14.126, 0.1, None),  # 15
        (5.493, 0.943, (1.5168, 64.2)),
        (6.501, 0.5, (2.00069, 25.5)),
        (3.992, d18, None),
        (13.349, 2.402, (1.54358, 55.7)),
        (-11.443, 0.1, None),  # 20
        (-13.724, 0.7, (1.60641, 27.2)),
        (412.266, d22, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.56, None),
        (INF, 0.5, (1.5168, 64.2)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8675278B2/embodiment-4")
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
