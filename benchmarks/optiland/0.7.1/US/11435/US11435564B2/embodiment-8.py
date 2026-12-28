"""US11435564B2/embodiment-8: zoom lens, 26 elements, 4.43 to 60.25 mm, f/1.86 to 2.78. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 34

POSITIONS = {  # focal length, F-number, half field, d21, d30, d33, d38
    1: (4.43, 1.86, 51.15, 0.65, 37.18, 16.56, 38.77),
    2: (16.0, 1.86, 18.97, 39.84, 2.74, 19.22, 31.35),
    3: (35.73, 1.86, 8.75, 52.9, 3.63, 11.16, 25.46),
    4: (60.25, 2.78, 5.22, 57.13, 5.75, 1.39, 28.88),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (0.0, 1.55794e-05, 3.20016e-06, -1.327e-07, 1.0761e-08, -3.22687e-10, 7.68367e-12, -1.17217e-12, 9.50211e-14, -4.11328e-15, 1.1117e-16, -1.90044e-18, 1.85027e-20, -7.32907e-23, -5.47558e-26),
    3: (0.0, -1.2235e-05, -2.25651e-06, 4.21309e-07, -7.36014e-08, 9.09915e-09, -7.12145e-10, 3.03359e-11, -3.21738e-13, -3.27059e-14, 1.59814e-15, -1.78508e-17, -6.53014e-19, 2.22652e-20, -2.02833e-22),
    10: (0.0, -2.80741e-06, 8.91209e-07, -2.59195e-08, 1.41946e-08, -2.66212e-09, 2.70879e-10, -1.44093e-11, 2.08398e-13, 1.68271e-14, -7.68929e-16, -4.83521e-18, 1.05336e-18, -2.6457e-20, 2.20104e-22),
    35: (-9.42308, 0.0, -7.6413e-07, 0.0, -9.77139e-10, 0.0, -1.47231e-12, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d21, d30, d33, d38):
    """Surfaces 1 to 51: radius, thickness, (index, Abbe number)."""
    return [
        (1369.886, 2.5, (1.83481, 42.7)),  # 1
        (31.98, 16.67, None),
        (176.286, 2.0, (1.83481, 42.7)),
        (87.278, 10.14, None),
        (-92.733, 1.8, (1.83481, 42.7)),  # 5
        (-1060.66, 0.15, None),
        (98.842, 4.66, (1.92286, 18.9)),
        (418.321, 4.3, None),
        (208.415, 7.58, (1.603, 65.4)),
        (-104.786, 4.41, None),  # 10
        (-1060.098, 8.76, (1.43387, 95.1)),
        (-54.638, 0.3, None),
        (-54.809, 1.7, (1.8, 29.8)),
        (-108.956, 0.18, None),
        (158.476, 1.7, (1.9165, 31.6)),  # 15
        (58.403, 13.34, (1.43875, 94.7)),
        (-136.985, 0.4, None),
        (1471.602, 8.95, (1.43387, 95.1)),
        (-70.914, 0.4, None),
        (116.211, 8.03, (1.76385, 48.5)),  # 20
        (-193.948, d21, None),
        (177.355, 0.7, (2.001, 29.1)),
        (20.62, 3.8, None),
        (-72.986, 0.7, (1.43875, 94.7)),
        (72.121, 2.19, None),  # 25
        (-229.294, 5.55, (1.85478, 24.8)),
        (-16.141, 0.7, (1.883, 40.8)),
        (127.945, 0.27, None),
        (41.03, 2.83, (1.64769, 33.8)),
        (-215.738, d30, None),  # 30
        (-35.014, 0.8, (1.72916, 54.7)),
        (44.29, 2.42, (1.84666, 23.8)),
        (396.716, d33, None),
        (INF, 1.0, None),  # 34: stop
        (73.671, 5.03, (1.58913, 61.1)),  # 35
        (-122.249, 0.5, None),
        (71.375, 4.59, (1.48749, 70.2)),
        (-1079.692, d38, None),
        (74.723, 6.0, (1.6398, 34.5)),
        (-66.536, 6.41, None),  # 40
        (-111.329, 0.9, (1.883, 40.8)),
        (21.005, 6.67, (1.48749, 70.2)),
        (-208.145, 0.5, None),
        (44.431, 8.11, (1.43875, 94.7)),
        (-22.238, 0.9, (2.001, 29.1)),  # 45
        (-47.166, 0.5, None),
        (103.238, 5.83, (1.48749, 70.2)),
        (-30.64, 4.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.5168, 64.2)),  # 50
        (INF, 7.45, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11435564B2/embodiment-8")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
