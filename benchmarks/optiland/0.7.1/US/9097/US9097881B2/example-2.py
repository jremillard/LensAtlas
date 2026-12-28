"""US9097881B2/example-2: zoom lens, 12 elements, 10.3 to 29.1 mm, f/3.59 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d8, d22
    1: (10.3, 3.59, 39.91, 23.30172, 18.51046),
    2: (17.3, 4.33, 25.64, 9.51054, 26.85868),
    3: (29.1, 5.8, 15.81, 1.28187, 40.93132),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.5114, 1.6354e-05, 4.5866e-07, -4.87e-09, 3.8661e-11),
    9: (0.0, -2.1261e-05, -1.6403e-07, 0.0, 0.0),
    22: (3.0626, 8.2358e-05, 4.983e-07, -3.2537e-09, 0.0),
}  # fmt: skip


def rows(d8, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (21.7269, 1.3, (1.851348, 40.1)),  # 1
        (9.4719, 5.75, None),
        (111.484, 1.0, (1.882997, 40.76)),
        (14.9963, 1.95, None),
        (22.309, 2.0, (1.84666, 23.78)),  # 5
        (33.1016, 0.2, None),
        (18.7069, 2.0, (1.80809, 22.79)),
        (43.2782, d8, None),
        (15.0616, 0.8, (1.83441, 37.28)),
        (9.5077, 2.0, (1.729157, 54.66)),  # 10
        (32.9673, 4.75728, None),
        (INF, 1.85, None),  # 12: stop
        (34.6096, 1.55, (1.48749, 70.45)),
        (-34.6096, 1.5, None),
        (27.5396, 1.85, (1.6172, 54.01)),  # 15
        (-19.796, 1.0, (1.755199, 27.51)),
        (-77.6432, 1.8, None),
        (-73.1879, 0.8, (1.8061, 40.94)),
        (14.151, 1.3, (1.6779, 55.4)),
        (36.2665, 1.15, None),  # 20
        (-64.5797, 1.15, (1.73077, 40.51)),
        (-30.4612, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9097881B2/example-2")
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
