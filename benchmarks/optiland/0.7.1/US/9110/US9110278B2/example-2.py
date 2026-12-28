"""US9110278B2/example-2: zoom lens, 16 elements, 11.3 to 23.3 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d12, d31
    1: (11.3, 4.1, 62.42, 35.63, 38.811925),
    2: (18.0, 4.1, 50.24, 11.32, 52.878268),
    3: (23.3, 4.1, 42.88, 2.0, 64.002997),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 8.21883e-06, -7.76339e-09, 7.51576e-12, -3.97942e-15, 8.79062e-19, 0.0),
    2: (0.0, 4.60093e-06, -2.60654e-09, 9.70241e-12, -3.87006e-15, -3.89386e-18, 0.0),
    4: (-0.813124, 1.2902e-05, -6.01423e-08, 5.35167e-11, -6.62488e-14, 6.40965e-17, 0.0),
    6: (-3.68713, 1.69004e-05, 1.26942e-08, 2.24261e-10, -1.06228e-12, 2.2838e-15, -7.14368e-20),
    31: (1.32754, 1.91236e-05, -2.19431e-09, 2.90687e-10, -1.44843e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d12, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (116.802, 3.5, (1.7725, 49.6)),  # 1
        (36.803, 11.86, None),
        (49.848, 3.5, (1.4971, 81.6)),
        (19.671, 10.84, None),
        (139.022, 2.8, (1.854, 40.4)),  # 5
        (39.65, 8.12, None),
        (-80.871, 2.0, (1.59522, 67.7)),
        (38.455, 4.01, None),
        (-266.681, 1.7, (1.59522, 67.7)),
        (50.285, 1.73, None),  # 10
        (45.349, 6.4, (1.883, 40.8)),
        (-91.148, d12, None),
        (INF, 0.5, None),  # 13: stop
        (23.627, 1.0, (1.91082, 35.3)),
        (13.527, 5.84, (1.6398, 34.5)),  # 15
        (309.605, 4.1, None),
        (70.421, 4.54, (1.54814, 45.8)),
        (-24.805, 0.23, None),
        (-26.417, 0.9, (1.91082, 35.3)),
        (74.786, 0.15, None),  # 20
        (26.165, 4.13, (1.59551, 39.2)),
        (-157.269, 1.5, None),
        (INF, 0.0, None),
        (66.212, 0.9, (1.83481, 42.7)),
        (13.147, 4.71, (1.497, 81.5)),  # 25
        (59.817, 0.15, None),
        (21.451, 6.01, (1.497, 81.5)),
        (-21.035, 0.15, None),
        (-37.854, 0.9, (1.7725, 49.6)),
        (14.807, 6.31, (1.58313, 59.4)),  # 30
        (-52.985, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9110278B2/example-2")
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
