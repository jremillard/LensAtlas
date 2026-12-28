"""US11036044B2/embodiment-4: lens with several focus positions, 15 elements, 34.19 to 34.28 mm,
f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d22, d25, d27
    1: (34.19, 1.45, 32.33, 6.11, 4.84, 12.95),
    2: (34.1, 1.45, 32.39, 3.62, 7.33, 12.94),
    3: (34.28, 1.45, 32.26, 8.95, 2.0, 12.94),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (4.82454, 1.27386e-05, 2.4658e-09, -1.63965e-11, 1.16481e-14),
}  # fmt: skip


def rows(d22, d25, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (320.116, 2.8, (1.51633, 64.1)),  # 1
        (41.977, 5.78, None),
        (174.176, 2.3, (1.51823, 58.9)),
        (39.095, 14.53, None),
        (83.274, 4.44, (1.7725, 49.6)),  # 5
        (-395.333, 6.26, None),
        (57.067, 5.14, (1.7725, 49.6)),
        (-200.681, 8.71, None),
        (607.365, 6.47, (1.7725, 49.6)),
        (-28.883, 1.5, (1.65412, 39.7)),  # 10
        (57.419, 4.23, None),
        (INF, 7.82, None),  # 12: stop
        (-19.812, 1.6, (1.80518, 25.4)),
        (162.417, 4.9, (1.83481, 42.7)),
        (-75.797, 0.2, None),  # 15
        (-470.465, 6.6, (1.7725, 49.6)),
        (-32.806, 0.2, None),
        (-154.187, 6.32, (1.7725, 49.6)),
        (-34.95, 4.33, None),
        (103.163, 3.1, (1.84666, 23.8)),  # 20
        (217.442, 2.0, (1.62041, 60.3)),
        (119.842, d22, None),
        (2574.05, 2.0, (1.883, 40.8)),
        (88.56, 6.33, (1.497, 81.5)),
        (-101.599, d25, None),  # 25
        (-115.563, 2.0, (1.90366, 31.3)),
        (-642.033, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11036044B2/embodiment-4")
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
