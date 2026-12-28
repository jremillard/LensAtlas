"""US8854504B2/example-2: zoom lens, 9 elements, 18.54 to 53.93 mm, f/3.58 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d8, d12, d14, d18
    1: (18.54, 3.58, 36.38, 22.96, 6.0, 4.54, 12.05, 18.99),
    2: (30.52, 4.3, 24.11, 9.92, 5.6, 8.47, 8.11, 29.45),
    3: (53.93, 5.88, 14.21, 1.37, 6.13, 14.43, 2.15, 48.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -1.47179e-05, -2.29373e-08, -1.09333e-11, 0.0),
    14: (0.0, 1.00286e-06, 6.22186e-08, -1.60037e-10, 0.0),
    16: (0.0, 4.18277e-05, 1.87229e-07, -1.01269e-09, 9.38284e-12),
}  # fmt: skip


def rows(d6, d8, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (36.527, 1.3, (1.8, 29.8)),  # 1
        (13.443, 5.86, None),
        (-79.22, 1.1, (1.816, 46.6)),
        (31.267, 0.1, None),
        (23.219, 2.5, (1.94595, 18)),  # 5
        (73.83, d6, None),
        (32.036, 1.73, (1.58313, 59.4)),
        (620.065, d8, None),
        (21.62, 0.8, (1.84666, 23.9)),
        (13.082, 4.58, (1.60311, 60.6)),  # 10
        (-41.541, 1.5, None),
        (INF, d12, None),  # 12: stop
        (-405.155, 1.8, (1.58913, 61.2)),
        (32.023, d14, None),
        (-82.084, 1.2, (1.58306, 30.2)),  # 15
        (-116.465, 0.37, None),
        (20.131, 2.63, (1.48749, 70.2)),
        (36.983, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8854504B2/example-2")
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
