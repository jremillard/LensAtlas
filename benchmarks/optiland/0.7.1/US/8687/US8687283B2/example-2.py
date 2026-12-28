"""US8687283B2/example-2: zoom lens, 12 elements, 5.2 to 66.35 mm, f/3.07 to 6.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d23, d25
    1: (5.2, 3.07, 33.54, 0.5, 17.05, 0.83, 2.69, 7.63),
    2: (23.36, 4.94, 8.4, 9.57, 3.43, 14.44, 3.81, 6.5),
    3: (66.35, 6.35, 2.98, 15.41, 0.3, 17.57, 9.1, 1.14),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.142262, -5.30387e-05, -3.49821e-06, -4.89416e-08, 1.11079e-08),
    14: (-0.173657, -4.02661e-05, -1.12563e-06, 1.77782e-08, 0.0),
    15: (17.6223, 7.94322e-05, 0.0, 0.0, 0.0),
    24: (0.0, -1.62823e-04, 5.7322e-08, -1.50667e-08, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d23, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (35.134, 1.1, (1.84666, 23.8)),  # 1
        (21.087, 4.24, (1.497, 81.5)),
        (-4957.011, 0.1, None),
        (20.999, 2.69, (1.713, 53.9)),
        (91.593, d5, None),  # 5
        (76.557, 1.05, (1.85135, 40.1)),
        (6.734, 2.87, None),
        (-12.636, 0.6, (1.883, 40.8)),
        (10.638, 0.42, None),
        (11.91, 1.81, (1.94595, 18)),  # 10
        (-85.156, 0.8, None),
        (INF, 8.0, (1.834, 37.2)),
        (INF, d13, None),
        (9.166, 3.19, (1.55332, 71.7)),
        (-80.894, 1.0, None),  # 15
        (INF, 1.0, None),  # 16: stop
        (11.303, 0.6, (1.84666, 23.8)),
        (7.527, 1.72, None),
        (14.004, 3.5, (1.51742, 52.4)),
        (-8.773, 0.6, (1.8061, 33.3)),  # 20
        (-18.354, d21, None),
        (-44.473, 0.7, (1.7725, 49.6)),
        (15.525, d23, None),
        (10.526, 4.04, (1.48749, 70.2)),
        (-17.054, d25, None),  # 25
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 4.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8687283B2/example-2")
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
