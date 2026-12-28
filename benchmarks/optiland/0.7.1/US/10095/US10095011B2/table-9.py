"""US10095011B2/table-9: zoom lens, 18 elements, 16.48 to 48.5 mm, f/2.9. Optiland 0.7.1.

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
    1: (16.48, 2.9, 42.7, 2.896, 21.483, 7.37, 37.4991),
    2: (28.36, 2.9, 27.5, 16.148, 8.696, 3.137, 51.221779),
    3: (48.5, 2.9, 16.9, 30.786, 1.1, 1.0, 68.311119),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.828e-05, -3.513e-08, 1.761e-10, -4.909e-13, 8.381e-16),
    18: (0.0, -1.952e-06, 1.246e-10, -1.088e-11, 5.016e-14, 0.0),
    27: (0.0, 2.729e-05, 3.857e-09, 5.713e-11, -1.286e-13, 0.0),
}  # fmt: skip


def rows(d5, d15, d22, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (469.978, 1.5, (1.84666, 23.8)),  # 1
        (136.287, 4.851, (1.7725, 49.6)),
        (552.997, 0.15, None),
        (58.14, 4.925, (1.7725, 49.6)),
        (142.356, d5, None),  # 5
        (72.163, 0.3, (1.52972, 42.7)),
        (49.575, 1.2, (1.883, 40.8)),
        (15.563, 10.308, None),
        (-38.848, 1.0, (1.883, 40.8)),
        (56.501, 0.443, None),  # 10
        (41.314, 4.976, (1.65412, 39.7)),
        (-30.538, 1.744, None),
        (-19.38, 1.0, (1.72916, 54.7)),
        (107.304, 3.355, (1.84666, 23.8)),
        (-46.273, d15, None),  # 15
        (INF, 1.5, None),  # 16: stop
        (48.315, 5.115, (1.7725, 49.5)),
        (-61.012, 0.2, None),
        (39.222, 3.462, (1.497, 81.6)),
        (207.889, 3.036, None),  # 20
        (-35.637, 1.2, (1.883, 40.8)),
        (125.679, d22, None),
        (35.766, 6.148, (1.497, 81.6)),
        (-44.245, 2.376, None),
        (470.224, 2.5, (1.84666, 23.8)),  # 25
        (60.545, 0.646, (1.52972, 42.7)),
        (418.598, 2.219, None),
        (-61.881, 1.0, (1.90366, 31.3)),
        (93.037, 5.645, (1.497, 81.6)),
        (-36.009, 1.0, None),  # 30
        (-253.333, 4.035, (1.744, 44.8)),
        (-39.917, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10095011B2/table-9")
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
