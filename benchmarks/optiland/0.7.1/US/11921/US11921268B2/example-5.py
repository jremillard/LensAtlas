"""US11921268B2/example-5: zoom lens, 22 elements, 45.23 to 137.91 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d14, d21, d23, d26, d39
    1: (45.23, 2.25, 25.57, 1.2, 31.99, 9.43, 19.42, 50.43),
    2: (73.42, 2.25, 16.42, 25.98, 6.62, 15.63, 12.31, 51.93),
    3: (137.91, 2.25, 8.92, 50.76, 6.21, 0.69, 1.38, 53.43),
}

ASPHERES = {  # surface: K, A4, A6, A8
    26: (0.0, 1.01077e-06, -2.22549e-11, 7.93069e-15),
}  # fmt: skip


def rows(d14, d21, d23, d26, d39):
    """Surfaces 1 to 39: radius, thickness, (index, Abbe number)."""
    return [
        (5000.0, 6.73, (1.51633, 64.1)),  # 1
        (-218.952, 0.2, None),
        (-468.83, 3.0, (1.64, 60.1)),
        (155.55, 28.09, None),
        (-137.297, 2.4, (1.64, 60.1)),  # 5
        (118.842, 4.35, (1.84666, 23.8)),
        (291.662, 3.53, None),
        (490.312, 8.33, (1.497, 81.5)),
        (-116.379, 0.3, None),
        (161.958, 2.5, (1.84666, 23.8)),  # 10
        (76.635, 13.18, (1.497, 81.5)),
        (-245.077, 0.3, None),
        (73.695, 9.68, (1.713, 53.9)),
        (365.649, d14, None),
        (322.974, 1.5, (1.53775, 74.7)),  # 15
        (40.58, 5.87, None),
        (-233.323, 1.5, (1.65412, 39.7)),
        (44.662, 4.66, (1.8081, 22.8)),
        (217.058, 4.42, None),
        (-51.734, 1.5, (1.72, 46)),  # 20
        (-172.075, d21, None),
        (-97.322, 1.5, (1.497, 81.5)),
        (INF, d23, None),
        (INF, 3.14, None),  # 24: stop
        (83.451, 5.77, (1.95375, 32.3)),  # 25
        (-376.283, d26, None),
        (60.853, 8.41, (1.43875, 94.7)),
        (-131.467, 0.29, None),
        (155.251, 1.5, (1.80518, 25.4)),
        (29.779, 9.9, (1.53775, 74.7)),  # 30
        (324.275, 10.58, None),
        (511.524, 6.4, (1.8061, 40.9)),
        (-41.253, 1.1, (1.95375, 32.3)),
        (-152.289, 3.78, None),
        (69.653, 13.97, (1.89286, 20.4)),  # 35
        (-32.235, 1.1, (1.85478, 24.8)),
        (36.547, 4.68, None),
        (71.131, 3.23, (1.53172, 48.8)),
        (997.399, d39, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11921268B2/example-5")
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
