"""US10473901B2/example-8: zoom lens, 20 elements, 24.77 to 67.85 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d7, d18, d29, d36, d39
    1: (24.77, 2.9, 42.4, 49.018, 3.2, 18.873, 1.5, 40.016),
    2: (47.5, 2.9, None, 12.518, 18.355, 9.373, 10.95, 40.02),
    3: (67.85, 2.9, None, 1.8, 30.7, 1.9, 18.413, 40.085),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.384, 2.66465e-06, -1.34312e-10, -5.72743e-14),
    3: (2.5, -9.48227e-07, -3.38888e-10, 0.0),
    26: (-29.0, 3.11252e-07, -7.78416e-10, 0.0),
    30: (-7.0, -1.99894e-06, 1.27933e-09, 0.0),
}  # fmt: skip


def rows(d7, d18, d29, d36, d39):
    """Surfaces 1 to 39: radius, thickness, (index, Abbe number)."""
    return [
        (171.22378, 2.9, (1.74389, 49.5)),  # 1
        (29.77139, 12.208, None),
        (-2272.734, 0.38, (1.56093, 36.6)),
        (-400.0, 2.1, (1.755, 52.3)),
        (59.96509, 0.2, None),  # 5
        (50.35816, 7.0, (1.902, 25.3)),
        (111.56759, d7, None),
        (INF, 0.2, None),
        (82.35931, 3.1, (1.75, 51)),
        (869.55661, 3.243, None),  # 10
        (65.7066, 4.15, (1.7725, 49.6)),
        (-400.15117, 0.889, None),
        (-142.76803, 1.55, (1.902, 25.3)),
        (49.72103, 1.379, None),
        (78.21406, 4.0, (1.7725, 49.6)),  # 15
        (-195.63433, 7.835, None),
        (58.26284, 5.676, (1.816, 46.6)),
        (-346.07444, d18, None),
        (INF, 2.0, None),  # 19: stop
        (-140.0, 1.2, (1.7725, 49.6)),  # 20
        (36.40792, 4.11, None),
        (-39.80791, 1.2, (1.72916, 54.7)),
        (-59.45079, 0.1, None),
        (69.32659, 3.085, (1.84666, 23.8)),
        (-134.48153, 0.93, None),  # 25
        (-251.99331, 1.1, (1.7725, 49.6)),
        (63.185, 0.868, None),
        (59.71324, 2.131, (1.86, 24.2)),
        (100.0, d29, None),
        (-900.0, 3.663, (1.55332, 71.7)),  # 30
        (-54.1844, 0.1, None),
        (84.94639, 5.806, (1.603, 65.5)),
        (-60.43832, 0.2, None),
        (278.20778, 6.81, (1.6516, 58.5)),
        (-32.56689, 1.4, (1.902, 28.5)),  # 35
        (191.68646, d36, None),
        (132.64391, 1.4, (1.83, 34)),
        (61.28313, 3.734, (1.59319, 67.9)),
        (735.0, d39, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10473901B2/example-8")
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
