"""US8279531B2/table-31: zoom lens, 9 elements, 5.06 to 22.062 mm, f/3.42 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d7, d15, d17, d21
    1: (5.06, 3.41984, 41.2302, 16.6602, 3.8, 2.6, 0.370616),
    2: (10.9699, 5.38986, None, 8.015, 5.2311, 9.814, 0.339383),
    3: (22.0618, 6.09991, None, 0.9, 11.3415, 10.8187, 0.399041),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -7.82078e-05, -2.22356e-06, 4.77213e-08, -9.42847e-10),
    9: (-0.370659, 1.88011e-04, 1.95044e-06, 7.98942e-08, 3.71832e-09),
    14: (0.0, -1.38155e-03, -6.73421e-06, -6.05089e-07, 0.0),
    16: (0.0, 1.46224e-04, 2.48664e-06, 1.18843e-08, 0.0),
    18: (0.0, 2.48033e-04, 1.83654e-07, -4.07955e-07, 0.0),
    19: (0.0, 7.39038e-04, -2.40974e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d17, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (27.6826, 0.7, (1.99, 30)),  # 1
        (9.882, 2.32, None),
        (INF, 8.76, (1.84666, 23.8)),
        (INF, 2.0715, None),
        (-7.3324, 0.4, (1.72916, 54.7)),  # 5
        (36.7937, 1.4705, (1.84666, 23.8)),
        (-16.3904, d7, None),
        (INF, -0.2, None),  # 8: stop
        (7.2431, 2.3525, (1.51443, 63.3)),
        (27.3476, 0.9973, None),  # 10
        (7.5781, 2.8997, (1.497, 81.6)),
        (-9.5294, 0.4, (1.8061, 33.3)),
        (19.4765, 0.3, None),
        (16.2468, 1.6654, (1.51443, 63.3)),
        (-13.2292, d15, None),  # 15
        (-21.978, 0.7, (1.60602, 57.4)),
        (7.0823, d17, None),
        (15.6443, 2.7029, (1.60602, 57.4)),
        (-15.9662, 3.0, None),
        (INF, 0.9, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8279531B2/table-31")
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
