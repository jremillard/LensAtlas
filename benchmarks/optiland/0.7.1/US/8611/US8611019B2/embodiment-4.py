"""US8611019B2/embodiment-4: zoom lens, 9 elements, 14.49 to 40.529 mm, f/3.64 to 5.82. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (14.4899, 3.64004, 40.3526, 21.4239, 2.0144, 5.7092, 14.198211),
    2: (24.2336, 5.61613, None, 8.2687, 6.229, 6.6757, 14.197631),
    3: (40.5291, 5.82422, None, 0.6, 12.6219, 9.1861, 14.195518),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 7.36274e-05, -2.97914e-06, 4.24574e-08, -3.45614e-10, 0.0, 0.0),
    4: (0.0, 3.22844e-05, -2.92524e-06, 3.72841e-08, -2.86615e-10, 0.0, 0.0),
    7: (0.0, -3.64171e-05, 1.17125e-06, -5.11644e-08, 6.47474e-10, 0.0, 0.0),
    8: (0.0, 3.56699e-05, 8.76431e-07, -4.54003e-08, 6.18027e-10, 0.0, 0.0),
    15: (0.0, 1e-04, -7.29148e-06, 1.52867e-07, 4.21601e-10, 0.0, 0.0),
    16: (0.0, 1.00598e-04, -6.20263e-06, 8.49849e-08, 9.0989e-10, 0.0, 0.0),
    17: (0.0, -5.89473e-05, 1.0336e-06, -1.20406e-08, 1.35577e-10, -1.40443e-12, 4.56988e-15),
    18: (0.0, -6.36352e-05, 5.31488e-07, -2.73313e-09, 6.85924e-11, -1.1868e-12, 4.16333e-15),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (21.1079, 0.8, (1.91082, 35.2)),  # 1
        (9.8307, 5.7642, None),
        (-23.4985, 0.45, (1.587, 59.6)),
        (-1000.0, 0.2, None),
        (29.9327, 1.4464, (1.94595, 18)),  # 5
        (87.0619, d6, None),
        (12.4244, 2.0556, (1.772, 50)),
        (-232.6356, 1.0, None),
        (INF, 2.2283, None),  # 9: stop
        (39.1913, 1.283, (1.8061, 33.3)),  # 10
        (6.946, 2.5666, (1.497, 81.6)),
        (-30.5482, 1.5, None),
        (47.9863, 1.2445, (1.53172, 48.8)),
        (-148.9492, d14, None),
        (-92.8234, 0.3, (1.81, 41)),  # 15
        (14.2131, d16, None),
        (32.7215, 3.3838, (1.81, 41)),
        (-83.6825, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8611019B2/embodiment-4")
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
