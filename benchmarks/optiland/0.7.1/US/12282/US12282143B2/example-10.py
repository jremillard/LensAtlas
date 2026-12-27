"""US12282143B2/example-10: zoom lens, 20 elements, 18.558 to 116.918 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d22, d30
    1: (18.558, 4.12, 39.3, 1.151, 37.445, 13.605, 3.699),
    2: (116.918, 4.12, None, 37.83, 0.766, 4.635, 12.669),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    6: (0.0, 1.2854937e-04, -3.5558622e-06, 6.849549e-08, -9.0858626e-10, 8.1567633e-12, -4.8144291e-14, 1.7742707e-16, -3.6730072e-19, 3.2332834e-22),
    7: (0.0, 1.3164014e-04, -3.0957647e-06, 3.6100446e-08, 2.5901215e-10, -1.6266487e-11, 2.583474e-13, -2.0726126e-15, 8.4679981e-18, -1.3872882e-20),
    23: (0.0, 5.882648e-06, 1.1314268e-07, -4.4525885e-10, 1.7664959e-11, 1.9292071e-13, -8.4507341e-15, 1.0455918e-16, -4.9603469e-19, 6.9817023e-22),
    24: (0.0, 1.5418921e-05, -7.0604721e-08, 7.1038682e-09, -1.5808629e-10, 2.6050603e-12, -2.5881727e-14, 1.4474591e-16, -2.4480238e-19, -4.7107094e-22),
    35: (0.0, -1.0514431e-04, 4.3732641e-06, -1.6357269e-07, 3.6230949e-09, -5.1538976e-11, 4.6736677e-13, -2.5925865e-15, 7.9031536e-18, -9.9440606e-21),
    36: (0.0, -6.0640508e-05, 2.4233855e-06, -7.3474756e-08, 1.2119495e-09, -1.1637832e-11, 5.519351e-14, -1.020818e-17, -1.034427e-18, 3.0979626e-21),
}  # fmt: skip


def rows(d5, d13, d22, d30):
    """Surfaces 1 to 40: radius, thickness, (index, Abbe number)."""
    return [
        (91.84686, 1.6, (1.92286, 20.88)),  # 1
        (58.82396, 8.278, (1.497, 81.54)),
        (-627.77761, 0.12, None),
        (54.29474, 4.917, (1.77535, 50.3)),
        (182.74851, d5, None),  # 5
        (-142.39144, 0.916, (1.85135, 40.1)),
        (16.89463, 5.872, None),
        (-34.63456, 0.802, (1.80059, 47.94)),
        (65.57284, 0.512, None),
        (36.97208, 3.21, (1.85896, 22.73)),  # 10
        (-78.21364, 0.438, None),
        (-50.35878, 0.8, (1.883, 40.76)),
        (-111.02423, d13, None),
        (INF, 0.776, None),  # 14: stop
        (44.6865, 3.703, (1.43875, 94.66)),  # 15
        (-21.62433, 0.8, (1.8485, 43.79)),
        (-61.20733, 0.12, None),
        (82.04244, 1.464, (1.87914, 33.82)),
        (20.8396, 4.612, (1.67476, 31.8)),
        (-37.33675, 0.12, None),  # 20
        (34.65611, 1.043, (1.80829, 47.17)),
        (28.81157, d22, None),
        (28.75093, 6.995, (1.58313, 59.38)),
        (-30.2265, 0.593, None),
        (-26.25641, 0.825, (1.9509, 32.12)),  # 25
        (168.00352, 0.838, None),
        (140.67716, 2.852, (1.43875, 94.66)),
        (-33.32263, 0.126, None),
        (64.93977, 3.892, (1.57706, 40.55)),
        (-53.29844, d30, None),  # 30
        (42.98121, 0.8, (1.77674, 33.66)),
        (15.24194, 12.262, None),
        (-33.87789, 7.76, (1.5, 55)),
        (-18.41119, 0.12, None),
        (-42.7901, 2.161, (1.58313, 59.38)),  # 35
        (-24.896, 0.79, None),
        (-20.00672, 2.003, (1.83899, 44.1)),
        (-31.70582, 10.0, None),
        (INF, 2.85, (1.51633, 64.14)),
        (INF, 5.189, None),  # 40
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12282143B2/example-10")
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
    # From surface 38, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[37:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
