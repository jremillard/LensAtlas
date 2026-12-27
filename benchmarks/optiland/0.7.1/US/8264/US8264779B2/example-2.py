"""US8264779B2/example-2: zoom lens, 19 elements, 7.28 to 140.9 mm, f/1.85 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d15, d22, d29, d34
    1: (7.28, 1.85, 41.95, 0.84, 35.93, 16.48, 1.16, 5.0, 12.09),
    2: (15.52, 2.7, None, 11.55, 26.05, 5.47, 11.36, 6.95, 9.23),
    3: (140.9, 4.0, None, 49.15, 1.96, 1.96, 1.34, 21.3, 13.65),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    9: (0.191153, -8.16826e-06, -1.50963e-05, -1.53325e-06, -4.44649e-07, 1.23776e-07, -3.59083e-09, -2.10347e-09, 1.38324e-10, 1.15685e-11, -1.08272e-12),
    16: (-0.479089, 4.15921e-06, 4.20451e-06, 5.94087e-07, -7.97995e-08, 1.31541e-08, -5.7067e-10, -1.06769e-10, 1.11759e-11, 1.04684e-13, -3.04889e-14),
    18: (-8.63108, -4.95445e-06, 2.10764e-05, -4.60041e-08, -2.50356e-07, 1.52212e-08, 1.28332e-09, -1.40631e-10, 6.26618e-12, -8.47521e-13, 6.82258e-14),
    25: (21.2748, -7.15376e-06, 1.51208e-05, -1.11615e-06, 1.25521e-07, 5.75057e-09, 2.31269e-09, -1.45382e-09, 1.93979e-10, -6.14722e-12, -2.12162e-13),
    30: (-0.0435563, 1.63742e-05, -4.47496e-06, 1.97738e-07, 2.02864e-08, -4.82207e-09, 1.5413e-09, -1.69235e-10, 7.57857e-12, -2.0792e-13, 1.29642e-15),
}  # fmt: skip


def rows(d7, d14, d15, d22, d29, d34):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (85.376, 1.7, (2.0033, 28.3)),  # 1
        (56.607, 5.6, (1.43875, 95)),
        (602.47, 0.1, None),
        (81.647, 3.1, (1.43875, 95)),
        (261.724, 0.1, None),  # 5
        (49.493, 4.8, (1.5924, 68.3)),
        (203.643, d7, None),
        (416.664, 0.85, (1.883, 40.8)),
        (12.53, 7.07, None),
        (-25.093, 2.2, (1.84666, 23.9)),  # 10
        (-17.982, 0.65, (1.741, 52.6)),
        (40.576, 1.05, None),
        (34.673, 2.65, (1.84666, 23.9)),
        (-141.301, d14, None),
        (INF, d15, None),  # 15: stop
        (15.259, 4.5, (1.816, 46.6)),
        (85.331, 2.63, None),
        (30.532, 1.0, (2.0033, 28.3)),
        (12.248, 2.02, None),
        (16.382, 0.8, (1.80518, 25.4)),  # 20
        (13.696, 4.4, (1.497, 81.5)),
        (-37.363, d22, None),
        (-30.606, 0.9, (1.497, 81.5)),
        (22.568, 1.1, None),
        (98.982, 1.2, (1.94595, 18)),  # 25
        (277.961, 0.72, None),
        (38.844, 3.3, (1.497, 81.5)),
        (-18.881, 0.6, (1.834, 37.2)),
        (-31.459, d29, None),
        (28.865, 1.7, (1.48749, 70.2)),  # 30
        (56.755, 1.03, None),
        (59.708, 3.3, (1.497, 81.5)),
        (-24.18, 0.65, (1.834, 37.2)),
        (-48.374, d34, None),
        (INF, 2.46, (1.51633, 64.1)),  # 35
        (INF, 1.93, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8264779B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
