"""US8687283B2/example-4: zoom lens, 13 elements, 5.18 to 77.84 mm, f/3.07 to 6.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d13, d15, d23, d25, d27
    1: (5.18, 3.07, 33.66, 0.54, 1.07, 14.41, 0.87, 7.9, 6.89),
    2: (22.15, 4.72, 8.85, 8.93, 2.0, 1.72, 12.62, 3.75, 11.07),
    3: (77.84, 6.58, 2.54, 15.47, 0.8, 0.3, 15.23, 12.2, 2.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.307667, -1.86268e-04, -1.07618e-05, 1.68517e-07, -1.2473e-08),
    16: (-0.459926, -1.01592e-04, -7.23915e-07, -2.32649e-08, 0.0),
    17: (7.16199, 1.91526e-04, 0.0, 0.0, 0.0),
    26: (0.0, -1.27346e-04, -2.39191e-07, -4.25156e-09, 0.0),
}  # fmt: skip


def rows(d5, d13, d15, d23, d25, d27):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (33.988, 1.1, (1.84666, 23.8)),  # 1
        (18.954, 4.32, (1.497, 81.5)),
        (276.484, 0.1, None),
        (19.958, 3.05, (1.7725, 49.6)),
        (89.026, d5, None),  # 5
        (87.941, 1.05, (1.85135, 40.1)),
        (5.981, 2.95, None),
        (-11.812, 0.6, (1.883, 40.8)),
        (13.923, 0.1, None),
        (12.756, 1.96, (1.94595, 18)),  # 10
        (-28.527, 0.1, None),
        (INF, 8.0, (1.834, 37.2)),
        (INF, d13, None),
        (-10.778, 0.6, (1.744, 44.8)),
        (-17.122, d15, None),  # 15
        (9.035, 2.66, (1.55332, 71.7)),
        (-21.218, 1.0, None),
        (INF, 1.0, None),  # 18: stop
        (11.057, 0.6, (1.84666, 23.8)),
        (7.134, 1.46, None),  # 20
        (15.755, 3.28, (1.51742, 52.4)),
        (-10.085, 0.6, (1.8061, 33.3)),
        (-20.239, d23, None),
        (-30.962, 0.7, (1.7725, 49.6)),
        (21.731, d25, None),  # 25
        (11.447, 3.37, (1.48749, 70.2)),
        (-17.876, d27, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 1.79, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8687283B2/example-4")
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
