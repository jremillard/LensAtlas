"""US8687283B2/example-5: zoom lens, 13 elements, 5.18 to 67.34 mm, f/3.07 to 6.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d5, d14, d22, d24, d26
    1: (5.18, 3.07, 33.66, 0.62, 14.56, 0.83, 4.56, 7.37),
    2: (22.0, 5.03, 8.91, 9.17, 2.95, 12.45, 5.39, 6.53),
    3: (67.34, 6.53, 2.93, 15.51, 0.3, 15.1, 10.23, 1.64),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.130253, -1.01931e-04, -8.32531e-06, 2.65338e-07, -5.76512e-09),
    15: (-0.453654, -1.16135e-04, -7.49732e-08, -1.33482e-08, 0.0),
    16: (4.34951, 1.13151e-04, 0.0, 0.0, 0.0),
    25: (0.0, -1.02524e-04, -8.0923e-07, -2.07183e-09, 0.0),
}  # fmt: skip


def rows(d5, d14, d22, d24, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (33.379, 1.1, (1.84666, 23.8)),  # 1
        (19.194, 4.81, (1.497, 81.5)),
        (194.668, 0.1, None),
        (21.494, 2.71, (1.7725, 49.6)),
        (112.144, d5, None),  # 5
        (174.42, 1.05, (1.85135, 40.1)),
        (6.309, 3.59, None),
        (-12.954, 0.6, (1.883, 40.8)),
        (22.255, 0.13, None),
        (17.073, 2.21, (1.94595, 18)),  # 10
        (-24.697, 4.8, None),
        (INF, 4.9, None),
        (-16.95, 0.6, (1.883, 40.8)),
        (-34.945, d14, None),
        (8.155, 2.7, (1.55332, 71.7)),  # 15
        (-25.294, 1.0, None),
        (INF, 1.0, None),  # 17: stop
        (11.782, 0.6, (1.84666, 23.8)),
        (6.687, 1.47, None),
        (12.671, 3.4, (1.58144, 40.8)),  # 20
        (-9.938, 0.6, (1.8061, 33.3)),
        (-37.106, d22, None),
        (-66.449, 0.7, (1.7725, 49.6)),
        (12.33, d24, None),
        (10.58, 3.91, (1.48749, 70.2)),  # 25
        (-17.28, d26, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 2.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8687283B2/example-5")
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
