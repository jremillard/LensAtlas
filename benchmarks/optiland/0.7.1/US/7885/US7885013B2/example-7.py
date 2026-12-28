"""US7885013B2/example-7: zoom lens, 9 elements, 5.11 to 49.06 mm, f/3.27 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d11, d14, d16
    1: (5.11, 3.27, 40.085, 0.18, 16.03, 0.11, 3.03, 4.01),
    2: (8.74, 4.16, 23.705, 3.42, 12.06, 0.21, 7.84, 3.4),
    3: (15.91, 5.05, 13.355, 8.11, 8.4, 0.32, 11.83, 3.34),
    4: (28.38, 5.7, 7.665, 12.68, 5.72, 0.28, 15.27, 3.16),
    5: (49.06, 6.0, 4.49, 16.18, 1.74, 0.26, 16.48, 3.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 7.4444e-06, -8.33092e-09, -3.71821e-11, 2.91551e-13),
    4: (9.661, -4.32718e-05, -6.38714e-07, 1.71954e-08, -9.58527e-11),
    5: (0.42, 4.73224e-05, 4.90359e-06, -3.23846e-07, -8.16179e-09),
    8: (-1.493, -3.78547e-04, -4.88735e-06, 4.57516e-07, -1.06817e-08),
    10: (1.107, -1.22603e-03, -4.54873e-05, -1.89979e-06, -8.94718e-08),
    11: (-5.742, 2.69445e-04, -1.08481e-05, -9.14413e-07, 1.47216e-07),
    15: (0.0, 7.97694e-05, -1.04934e-06, 0.0, 0.0),
    16: (0.0, 1.25993e-04, -1.93046e-06, 1.76452e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d11, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (25.246, 0.8, (2.0017, 20.64)),  # 1
        (17.504, 3.62, (1.7725, 49.6)),
        (-153.282, d3, None),
        (-305.214, 0.8, (1.83481, 42.71)),
        (6.969, 2.49, None),  # 5
        (-113.524, 1.41, (2.10225, 16.79)),
        (-17.342, 0.8, (1.83481, 42.71)),
        (47.705, d8, None),
        (INF, 0.3, None),  # 9: stop
        (5.785, 2.49, (1.6935, 53.21)),  # 10
        (-18.928, d11, None),
        (5.454, 1.46, (1.497, 81.54)),
        (39.519, 0.75, (2.0033, 28.27)),
        (3.569, d14, None),
        (23.547, 2.89, (1.7433, 49.33)),  # 15
        (-15.63, d16, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7885013B2/example-7")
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
