"""US9086579B2/embodiment-7: zoom lens, 6 elements, 5.199 to 19.27 mm, f/3.16 to 6.79. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d14
    1: (5.1986, 3.16472, 37.4101, 11.5554, 3.6829, 2.8857, 0.412454),
    2: (9.9948, 4.41652, None, 4.3796, 8.2387, 2.7113, 0.391891),
    3: (19.2696, 6.78785, None, 0.5, 16.5344, 2.8213, 0.373358),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -1.42338e-04, 4.38191e-05, -9.30563e-06, 7.86242e-07, -4.15479e-08, 8.76075e-10, 6.2141e-12),
    4: (0.0, -4.61356e-04, 4.81903e-06, -3.02859e-06, -3.22742e-08, 6.22407e-09, 0.0, 0.0),
    9: (0.0, -4.86221e-03, 7.27221e-05, -2.92714e-04, 7.11677e-05, -6.0983e-06, 0.0, 0.0),
    11: (0.0, 6.20292e-05, 4.59789e-05, -3.57498e-07, -1.90404e-07, 6.34574e-09, 0.0, 0.0),
    12: (0.0, 7.00267e-04, -3.95506e-05, 8.15756e-06, -6.00854e-07, 1.35389e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (114.7161, 0.3, (1.72916, 54.7)),  # 1
        (5.0969, 1.3716, None),
        (7.316, 1.4811, (1.6069, 27)),
        (16.0814, d4, None),
        (INF, -0.2, None),  # 5: stop
        (4.1954, 1.6905, (1.72916, 54.7)),
        (-5.9966, 0.4, (1.62004, 36.3)),
        (13.5998, 0.4897, None),
        (7.3609, 0.9577, (1.6069, 27)),
        (3.7745, d10, None),  # 10
        (147.8988, 1.6864, (1.52996, 55.8)),
        (-10.1567, d12, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d14, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9086579B2/embodiment-7")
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
