"""US9709779B2/example-2: zoom lens, 20 elements, 10.303 to 96.993 mm, f/4.12 to 5.81. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d17, d33
    1: (10.3026, 4.12, 40.44283, 2.10606, 19.66416, 4.27874, 3.43763, 14.056796),
    2: (30.0, 5.48, None, 20.13084, 6.24359, 4.97381, 2.74256, 27.805321),
    3: (96.99284, 5.81, None, 40.20889, 1.8, 1.8, 5.91637, 34.115549),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (19.0, 9.17458e-05, -6.51986e-07, 2.6989e-09, -1.23751e-11),
    23: (-0.5177, -7.24815e-06, -3.60139e-07, 4.0563e-09, 0.0),
    33: (-21.0, -1.2278e-04, 8.2836e-07, -6.05245e-09, -9.88805e-11),
}  # fmt: skip


def rows(d5, d13, d14, d17, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (145.1831, 1.7, (2.001, 29.14)),  # 1
        (36.639, 8.1, (1.49782, 82.57)),
        (-399.3519, 0.1, None),
        (43.2076, 6.0, (1.883, 40.66)),
        (INF, d5, None),  # 5
        (436.5967, 0.1, (1.55389, 38.09)),
        (87.0031, 1.1, (1.83481, 42.73)),
        (8.3001, 5.35, None),
        (-12.6073, 1.0, (1.755, 52.34)),
        (-32.7993, 0.8, None),  # 10
        (41.1197, 2.95, (1.80809, 22.74)),
        (-19.6043, 0.9, (1.883, 40.66)),
        (-73.1316, d13, None),
        (INF, d14, None),  # 14: stop
        (22.3725, 0.9, (1.90265, 35.73)),  # 15
        (12.2299, 3.45, (1.67003, 47.14)),
        (-59.6992, d17, None),
        (13.739, 3.6, (1.49782, 82.57)),
        (-24.8201, 0.9, (2.00069, 25.46)),
        (-270.0138, 2.2, None),  # 20
        (-117.0547, 2.05, (1.84666, 23.8)),
        (-15.985, 1.0, (1.77377, 47.25)),
        (24.175, 2.0836, None),
        (66.3654, 2.8, (1.56883, 56)),
        (-15.4473, 0.1, None),  # 25
        (44.9939, 2.75, (1.51742, 52.2)),
        (-15.2012, 0.9, (1.90366, 31.27)),
        (29.9926, 0.3, None),
        (14.6093, 5.05, (1.6727, 32.19)),
        (-9.1997, 0.9, (2.00069, 25.46)),  # 30
        (-24.3892, 1.4, None),
        (-12.8617, 1.0, (1.85135, 40.1)),
        (-27.4946, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9709779B2/example-2")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
