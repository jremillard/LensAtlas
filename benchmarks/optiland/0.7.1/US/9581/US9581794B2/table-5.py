"""US9581794B2/table-5: zoom lens, 10 elements, 5.5 to 63.47 mm, f/2.9 to 6.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d18, d20, d22
    1: (5.5, 2.9, 40.27, 1.0, 19.82, 3.81, 5.59, 1.154219),
    2: (19.1, 4.09, 13.47, 11.63, 4.75, 4.87, 12.56, 1.147298),
    3: (63.47, 6.34, 4.0, 22.71, 1.11, 29.24, 7.6, 1.148381),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -2.08516e-03, 8.8894e-05, -1.00114e-06, -5.14422e-08, 1.35625e-09),
    8: (0.0, -2.52533e-03, 1.06052e-04, -3.08752e-06, 3.18295e-08, 8.67466e-11),
    17: (0.0, 7.71615e-04, 1.47292e-04, -5.48293e-05, 1.14044e-05, -6.86498e-07),
    18: (0.0, 2.4618e-03, 1.74564e-04, -4.46356e-05, 1.15431e-05, -6.99914e-07),
    19: (0.0, 3.76761e-05, -2.00517e-05, 9.2377e-07, -2.69752e-08, 3.77075e-10),
    20: (0.0, 7.02921e-05, -2.57839e-05, 1.3736e-06, -4.13046e-08, 5.54095e-10),
}  # fmt: skip


def rows(d4, d10, d18, d20, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (22.467, 1.0, (2.001, 29.13)),  # 1
        (16.918, 0.25, None),
        (17.408, 4.27, (1.618, 63.39)),
        (-478.121, d4, None),
        (-58.014, 0.7, (1.83481, 42.72)),  # 5
        (6.588, 3.18, None),
        (21.664, 0.8, (1.54358, 55.71)),
        (9.743, 0.2, None),
        (20.911, 1.58, (1.94594, 17.98)),
        (1430.33, d10, None),  # 10
        (INF, 0.6, None),  # 11: stop
        (8.39, 1.39, (1.72916, 54.67)),
        (35.086, 0.1, None),
        (6.986, 2.7, (1.618, 63.39)),
        (26.343, 0.63, (2.001, 29.13)),  # 15
        (4.822, 0.1, None),
        (4.655, 1.26, (1.54358, 55.71)),
        (10.458, d18, None),
        (14.038, 2.12, (1.54358, 55.71)),
        (-155.263, d20, None),  # 20
        (INF, 0.8, (1.5168, 64.2)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9581794B2/table-5")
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
