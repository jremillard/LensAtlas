"""US8928989B2/example-4: zoom lens, 13 elements, 5.15 to 35.18 mm, f/3.07 to 5.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d22, d24, d27, d31
    1: (5.15, 3.07, 32.89, 0.97, 2.7, 17.69, 0.97, 8.76, 5.77, 0.502132),
    2: (16.71, 4.79, 13.05, 8.64, 1.67, 4.28, 6.39, 16.54, 5.98, 0.501773),
    3: (35.18, 5.74, 6.29, 15.43, 0.98, 0.3, 12.1, 15.77, 5.02, 0.517825),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-0.109678, -4.44213e-05, -6.06895e-07, 0.0),
    16: (-1.32529, 8.46085e-05, -1.95426e-07, -5.16392e-10),
    17: (22.1785, 8.92541e-05, 0.0, 0.0),
    21: (-1.0004, -3.56047e-05, 5.224e-08, -2.1928e-08),
}  # fmt: skip


def rows(d5, d11, d15, d22, d24, d27, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (35.84, 1.2, (1.84666, 23.9)),  # 1
        (23.085, 3.2, (1.55332, 71.7)),
        (219.562, 0.1, None),
        (29.929, 1.7, (1.6968, 55.5)),
        (137.857, d5, None),  # 5
        (-458.44, 1.05, (1.84954, 40.1)),
        (6.96, 3.66, None),
        (-10.889, 0.6, (1.883, 40.8)),
        (827.269, 0.1, None),
        (33.8, 1.7, (1.94595, 18)),  # 10
        (-24.698, d11, None),
        (INF, 9.5, (1.834, 37.2)),
        (INF, 1.03, None),
        (-9.467, 0.6, (1.48749, 70.2)),
        (-11.446, d15, None),  # 15
        (9.241, 2.35, (1.58313, 59.4)),
        (-41.011, 1.0, None),
        (INF, 1.0, None),  # 18: stop
        (19.669, 0.6, (1.84666, 23.9)),
        (8.446, 1.23, None),  # 20
        (14.484, 2.0, (1.48749, 70.2)),
        (-22.344, d22, None),
        (-39.402, 0.7, (1.55332, 71.7)),
        (29.97, d24, None),
        (16.444, 2.8, (1.55332, 71.7)),  # 25
        (-23.252, 0.6, (1.7725, 49.6)),
        (-40.048, d27, None),
        (INF, 0.3, (1.51633, 64.1)),
        (INF, 1.5, None),
        (INF, 0.5, (1.51633, 64.1)),  # 30
        (INF, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8928989B2/example-4")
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
