"""US7755844B2/embodiment-1: zoom lens, 16 elements, 10.51 to 107.09 mm, f/2.79 to 5.88. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d26, d36
    1: (10.51, 2.79, 40.37, 1.3, 18.9706, 5.7919, 2.5, 0.51017),
    2: (26.5, 4.05, 17.285, 11.7055, 8.8428, 3.2773, 18.6717, 0.528332),
    3: (70.0, 5.65, 6.71, 27.4463, 3.6767, 1.8908, 34.1956, 0.554348),
    4: (107.09, 5.88, 4.42, 32.7112, 1.3, 1.2, 40.2742, 0.567345),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.4334, -5.5195e-05, -5.9679e-07, 2.1628e-09, -8.473e-11),
    21: (-1.4185, -1.5577e-04, -1.0156e-06, 2.6592e-09, -9.3276e-11),
    23: (2.6126, 1.6577e-04, 5.6884e-07, -5.2215e-10, 4.9556e-11),
}  # fmt: skip


def rows(d5, d13, d21, d26, d36):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (60.1977, 1.2, (1.84666, 23.78)),  # 1
        (38.7538, 4.53, (1.497, 81.54)),
        (-796.132, 0.5, None),
        (50.782, 3.0, (1.6485, 53.03)),
        (248.3879, d5, None),  # 5
        (400.0, 1.0, (1.80139, 45.45)),
        (12.0931, 3.39, None),
        (-38.3755, 0.85, (1.7725, 49.6)),
        (20.507, 0.16, None),
        (20.4766, 3.14, (1.8081, 22.76)),  # 10
        (-31.7038, 0.45, None),
        (-23.2526, 0.85, (1.755, 52.32)),
        (809.1098, d13, None),
        (INF, 0.5, None),  # 14: stop
        (17.9565, 2.41, (1.618, 63.33)),  # 15
        (-32.0861, 0.1, None),
        (26.8959, 2.47, (1.497, 81.54)),
        (-16.6775, 0.8, (1.883, 40.76)),
        (85.1968, 1.75, None),
        (-9.4552, 0.94, (1.80139, 45.45)),  # 20
        (-12.6387, d21, None),
        (29.4653, 2.63, (1.618, 63.33)),
        (-18.1939, 0.5, None),
        (18.5749, 3.06, (1.603, 65.44)),
        (-18.3613, 1.09, (1.7725, 49.6)),  # 25
        (13.2806, d26, None),
        (29.6484, 2.8, (1.497, 81.54)),
        (-199.5333, 1.73, None),
        (-47.4582, 0.85, (1.713, 53.86)),
        (-136.3316, 7.83, None),  # 30
        (INF, 1.0, (1.5168, 64.12)),
        (INF, 1.5, None),
        (INF, 1.87, (1.5168, 64.12)),
        (INF, 0.4, None),
        (INF, 0.7, (1.5168, 64.12)),  # 35
        (INF, d36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7755844B2/embodiment-1")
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
