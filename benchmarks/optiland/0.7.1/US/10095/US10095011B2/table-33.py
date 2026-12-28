"""US10095011B2/table-33: zoom lens, 18 elements, 16.48 to 48.5 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d22, d32
    1: (16.48, 2.9, 42.0, 2.794, 20.451, 7.37, 37.498987),
    2: (28.36, 2.9, 26.8, 15.364, 8.497, 3.126, 51.002554),
    3: (48.5, 2.9, 16.3, 28.111, 1.1, 1.0, 68.1097),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 2.081e-05, -4.656e-08, 2.295e-10, -6.611e-13, 1.09e-15),
    18: (0.0, -1.87e-06, -2.03e-09, -6.319e-12, 3.177e-14, 0.0),
    27: (0.0, 2.638e-05, 7.548e-09, 2.182e-11, -1.747e-14, 0.0),
}  # fmt: skip


def rows(d5, d15, d22, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (455.149, 1.5, (1.84666, 23.8)),  # 1
        (131.963, 4.942, (1.7725, 49.6)),
        (546.122, 0.15, None),
        (52.585, 5.486, (1.755, 52.3)),
        (136.227, d5, None),  # 5
        (81.763, 0.3, (1.52972, 42.7)),
        (53.214, 1.2, (1.883, 40.8)),
        (14.964, 9.652, None),
        (-37.59, 1.0, (1.883, 40.8)),
        (57.045, 0.426, None),  # 10
        (40.427, 5.097, (1.65412, 39.7)),
        (-29.345, 1.727, None),
        (-18.881, 1.0, (1.72916, 54.7)),
        (101.578, 3.36, (1.84666, 23.8)),
        (-45.58, d15, None),  # 15
        (INF, 1.5, None),  # 16: stop
        (50.631, 4.684, (1.7725, 49.5)),
        (-76.96, 0.2, None),
        (35.316, 4.546, (1.43875, 95)),
        (-152.635, 3.818, None),  # 20
        (-34.238, 1.2, (1.83481, 42.7)),
        (81.143, d22, None),
        (35.069, 6.684, (1.497, 81.6)),
        (-41.334, 1.0, None),
        (527.008, 2.2, (1.84666, 23.8)),  # 25
        (74.427, 0.5, (1.52972, 42.7)),
        (565.323, 2.115, None),
        (-65.06, 1.0, (1.90366, 31.3)),
        (75.191, 5.88, (1.497, 81.6)),
        (-35.471, 1.0, None),  # 30
        (-273.505, 5.371, (1.72, 43.7)),
        (-40.134, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10095011B2/table-33")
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
