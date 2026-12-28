"""US8149515B2/example-5: zoom lens, 12 elements, 7 to 53.74 mm, f/3.11 to 4.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d21, d24
    1: (7.0, 3.11, 29.0, 0.6, 11.42, 13.03, 13.55, 7.66),
    2: (20.15, 3.71, 10.9, 7.26, 4.73, 5.45, 19.47, 9.28),
    3: (53.74, 4.44, 4.13, 11.71, 0.3, 2.8, 28.93, 2.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.867091, -2.07518e-05, 1.42567e-07, -2.529e-08, 3.48108e-10),
    16: (-0.448898, -7.59908e-05, -2.63291e-07, -8.45311e-09, 0.0),
    20: (0.422377, 3.44407e-06, 2.43684e-07, 5.78953e-08, 0.0),
    22: (0.122038, -1.60158e-06, 2.33052e-06, -9.37529e-08, 1.44928e-09),
}  # fmt: skip


def rows(d5, d11, d13, d21, d24):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (47.94, 1.2, (1.84666, 23.8)),  # 1
        (23.137, 5.05, (1.5924, 68.3)),
        (-259.356, 0.05, None),
        (21.007, 4.05, (1.7725, 49.6)),
        (87.358, d5, None),  # 5
        (71.299, 0.7, (1.883, 40.8)),
        (8.213, 3.67, None),
        (-14.347, 0.7, (1.883, 40.8)),
        (23.448, 0.05, None),
        (16.39, 1.95, (2.14352, 17.8)),  # 10
        (723.372, d11, None),
        (INF, 8.5, (1.834, 37.2)),
        (INF, d13, None),
        (100.0, 1.0, (1.834, 37.2)),
        (39.837, 2.93, None),  # 15
        (8.475, 2.8, (1.651, 56.2)),  # 16: stop
        (-199.396, 1.04, None),
        (24.325, 0.7, (1.8061, 33.3)),
        (8.059, 0.62, None),
        (23.985, 1.98, (1.497, 81.6)),  # 20
        (-24.828, d21, None),
        (13.596, 2.67, (1.51633, 64.1)),
        (-38.595, 0.6, (1.84666, 23.8)),
        (1059.708, d24, None),
        (INF, 0.31, (1.54427, 70.6)),  # 25
        (INF, 0.5, (1.494, 75)),
        (INF, 0.4, None),
        (INF, 0.5, (1.49831, 65.1)),
        (INF, 0.22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8149515B2/example-5")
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
