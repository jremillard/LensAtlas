"""US12174356B2/table-6: zoom lens, 7 elements, 20.01 to 43.65 mm, f/4.6 to 6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d15
    1: (20.01, 4.6, 31.79, 30.31, 33.77),
    2: (27.0, 5.15, 26.84, 17.03, 39.37),
    3: (43.65, 6.5, 17.38, 2.54, 52.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.82744e-05, -4.01528e-07, 4.7013e-09, -1.93064e-11),
    4: (0.0, -3.88075e-05, -4.28587e-07, 4.87774e-09, -2.07859e-11),
    14: (0.0, -4.11964e-05, 6.94293e-07, -5.20928e-08, 1.13182e-09),
    15: (0.0, -8.4943e-06, -1.54892e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (32.515, 1.0, (1.6779, 55.3)),  # 1
        (13.169, 6.71, None),
        (-1000.0, 1.7, (1.5311, 55.9)),
        (45.486, 0.4, None),
        (23.627, 2.02, (2.00069, 25.5)),  # 5
        (34.676, d6, None),
        (115.005, 1.73, (1.72916, 54.7)),
        (-48.763, 1.0, None),
        (INF, 1.5, None),  # 9: stop
        (14.904, 2.63, (1.72916, 54.7)),  # 10
        (-272.635, 1.63, None),
        (-35.401, 0.7, (1.90366, 31.3)),
        (17.894, 4.57, None),
        (-80.549, 2.34, (1.5311, 55.9)),
        (-13.809, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12174356B2/table-6")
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
