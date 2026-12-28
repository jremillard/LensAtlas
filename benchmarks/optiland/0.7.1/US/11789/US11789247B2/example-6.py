"""US11789247B2/example-6: zoom lens, 11 elements, 6 to 17.7 mm, f/2.88 to 4.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d17, d19, d21
    1: (6.0, 2.88, 47.2, 13.66, 1.75, 3.04, 6.17),
    2: (9.68, 3.55, 37.77, 6.31, 4.47, 6.26, 5.38),
    3: (17.7, 4.63, 24.03, 1.19, 8.66, 13.91, 2.94),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, -3.09011e-04, -2.63028e-06, -2.28712e-07, 5.66325e-09, -1.13428e-10),
    10: (0.0, -7.27532e-05, -4.31905e-07, 3.97968e-08, -1.80914e-09, 0.0),
    11: (0.0, 1.62323e-04, -1.35545e-06, 3.64737e-08, -1.79186e-09, 0.0),
    19: (0.0, 1.60864e-04, -2.91579e-06, 9.20228e-08, -2.14039e-09, 0.0),
}  # fmt: skip


def rows(d8, d17, d19, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (20.349, 0.8, (1.883, 40.8)),  # 1
        (7.466, 2.6, None),
        (14.429, 0.7, (1.59201, 67)),
        (7.083, 3.98, None),
        (-14.502, 0.5, (1.497, 81.5)),  # 5
        (103.808, 0.1, None),
        (24.117, 1.66, (2.00069, 25.5)),
        (-220.82, d8, None),
        (INF, 0.5, None),  # 9: stop
        (8.782, 2.56, (1.76802, 49.2)),  # 10
        (-29.057, 1.41, None),
        (-23.872, 0.4, (1.883, 40.8)),
        (6.752, 2.85, (1.497, 81.5)),
        (-19.076, 0.15, None),
        (16.287, 0.4, (1.91082, 35.3)),  # 15
        (8.035, 3.33, (1.497, 81.5)),
        (-12.166, d17, None),
        (102.415, 0.4, (1.59201, 67)),
        (13.404, d19, None),
        (258.282, 2.16, (1.72916, 54.7)),  # 20
        (-25.288, d21, None),
        (INF, 0.59, (1.51633, 64.1)),
        (INF, 0.71, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 1.2, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11789247B2/example-6")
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
