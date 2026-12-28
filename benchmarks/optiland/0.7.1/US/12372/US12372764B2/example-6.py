"""US12372764B2/example-6: zoom lens, 12 elements, 100 to 350 mm, f/5.8 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d5, d8, d11, d15, d18, d20, d22
    1: (100.0, 5.8, 12.21, 14.58, 41.5, 5.0, 10.16, 25.67, 22.61, 29.91),
    2: (181.29, 7.0, 6.81, 53.93, 23.09, 3.36, 8.52, 42.03, 12.33, 45.52),
    3: (350.0, 8.0, 3.54, 97.73, 2.6, 1.53, 1.0, 65.93, 0.9, 62.89),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -1.82591e-05, -3.28414e-07, 3.26981e-09, -3.45786e-11, 7.88756e-14),
    11: (0.0, -7.18371e-06, -3.69839e-07, 4.13299e-09, -4.1112e-11, 1.06406e-13),
    14: (0.0, 6.94676e-05, -3.36098e-07, 4.13862e-09, -3.50812e-11, 1.18904e-13),
    15: (0.0, 5.41469e-05, -2.50303e-07, 2.53834e-09, -2.06649e-11, 6.7325e-14),
}  # fmt: skip


def rows(d5, d8, d11, d15, d18, d20, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (146.96, 3.56, (1.48749, 70.2)),  # 1
        (2970.292, 0.15, None),
        (136.612, 1.9, (1.6134, 44.3)),
        (57.926, 5.8, (1.497, 81.5)),
        (1014.952, d5, None),  # 5
        (-98.695, 1.0, (1.804, 46.5)),
        (32.967, 2.85, (2.0509, 26.9)),
        (83.134, d8, None),
        (INF, 0.6, None),  # 9: stop
        (91.871, 2.4, (1.4971, 81.6)),  # 10
        (-108.954, d11, None),
        (87.448, 3.76, (1.497, 81.5)),
        (-30.162, 2.39, None),
        (-19.786, 2.0, (1.6804, 18.1)),
        (-26.414, d15, None),  # 15
        (12798.799, 2.24, (1.963, 24.1)),
        (-49.891, 0.95, (1.83481, 42.7)),
        (37.33, d18, None),
        (127.306, 5.9, (1.48749, 70.2)),
        (-50.154, d20, None),  # 20
        (-52.612, 1.5, (1.43875, 94.7)),
        (102.645, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12372764B2/example-6")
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
