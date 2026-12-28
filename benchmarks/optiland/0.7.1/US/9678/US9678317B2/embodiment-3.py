"""US9678317B2/embodiment-3: zoom lens, 23 elements, 45 to 450 mm, f/4 to 5.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d9, d18, d21, d40
    1: (45.0, 4.0, 19.01, 2.58, 105.87, 1.62, 50.53756),
    2: (225.0, 4.0, 3.94, 84.86, 9.62, 15.59, 50.577658),
    3: (450.0, 5.44, 1.97, 102.53, 5.63, 1.9, 50.594044),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (26.6952, 1.14636e-08, -6.88265e-10, 5.30064e-13, -2.68365e-15, 3.77686e-18),
    23: (-1.35273, 4.87432e-07, 6.8922e-11, 8.71132e-13, -1.68652e-15, 1.79632e-18),
}  # fmt: skip


def rows(d9, d18, d21, d40):
    """Surfaces 1 to 40: radius, thickness, (index, Abbe number)."""
    return [
        (157.51, 3.24, (1.7725, 49.6)),  # 1
        (95.072, 19.46, (1.43387, 95.1)),
        (-191.109, 1.0, None),
        (-166.514, 2.59, (1.7725, 49.6)),
        (-710.449, 18.15, None),  # 5
        (176.125, 10.1, (1.497, 81.5)),
        (-264.901, 0.12, None),
        (131.655, 5.69, (1.43387, 95.1)),
        (231.485, d9, None),
        (187.641, 1.2, (1.755, 52.3)),  # 10
        (29.33, 7.31, None),
        (-89.656, 1.2, (1.59522, 67.7)),
        (42.559, 6.16, (1.72047, 34.7)),
        (-149.5, 2.87, None),
        (-43.838, 1.2, (1.59522, 67.7)),  # 15
        (112.394, 0.2, None),
        (71.657, 4.37, (1.6134, 44.3)),
        (-190.404, d18, None),
        (-74.782, 1.2, (1.816, 46.6)),
        (143.656, 3.5, (1.84666, 23.8)),  # 20
        (-433.333, d21, None),
        (159.347, 5.57, (1.72916, 54.7)),
        (-80.436, 0.15, None),
        (38.413, 9.36, (1.497, 81.5)),
        (-136.507, 1.2, (2.0033, 28.3)),  # 25
        (160.444, 0.2, None),
        (39.891, 7.6, (1.618, 63.3)),
        (-325.501, 12.6, None),
        (INF, 1.97, None),  # 29: stop
        (-385.088, 0.9, (1.883, 40.8)),  # 30
        (19.984, 8.25, (1.43875, 94.9)),
        (-29.856, 1.5, None),
        (-25.114, 4.24, (1.65412, 39.7)),
        (-14.89, 0.9, (1.7725, 49.6)),
        (-98.116, 2.38, None),  # 35
        (-66.091, 0.8, (1.816, 46.6)),
        (61.343, 4.37, (1.72047, 34.7)),
        (-34.826, 30.44, None),
        (-249.121, 2.56, (1.6134, 44.3)),
        (-96.914, d40, None),  # 40
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9678317B2/embodiment-3")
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
