"""US9964744B2/example-5: zoom lens, 13 elements, 13.008 to 85.975 mm, f/3.43 to 6.25. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d19, d23, d25
    1: (13.008, 3.427, 43.55, 0.8, 14.973, 2.504, 2.005, 15.406028),
    2: (34.908, 5.256, None, 13.975, 6.995, 5.173, 16.009, 15.411817),
    3: (85.975, 6.248, None, 30.372, 2.3, 7.699, 20.413, 15.416884),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -5.8486e-05, 2.1361e-06, -6.7603e-09, -8.36e-11, 0.0),
    9: (0.0, -3.0734e-05, 2.0841e-06, -8.3797e-10, -1.5434e-10, 0.0),
    12: (0.0, -8.8696e-05, -5.4474e-09, -1.5725e-08, -5.3981e-10, -3.7672e-11),
    13: (0.0, -6.5884e-05, 2.3683e-07, -7.443e-08, -9.1796e-10, -1.5468e-11),
    18: (0.0, -2.4335e-04, -4.1268e-06, 8.8748e-08, 0.0, 0.0),
    19: (0.0, 7.0518e-05, -3.4462e-06, 1.4111e-07, 0.0, 0.0),
    22: (0.0, -8.8896e-05, -1.2543e-06, -1.1031e-07, 1.2161e-09, 0.0),
    23: (0.0, -9.4396e-05, 1.3516e-06, -1.4983e-07, 2.0318e-09, 0.0),
    24: (0.0, -5.842e-05, 5.222e-07, -1.013e-09, -2.057e-12, 0.0),
    25: (0.0, -2.7676e-05, 2.3776e-07, 8.3898e-10, -4.3955e-12, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (59.515, 1.4, (1.92286, 20.88)),  # 1
        (46.296, 6.5, (1.497, 81.61)),
        (-2251.192, 0.1, None),
        (38.143, 4.034, (1.497, 81.61)),
        (109.792, d5, None),  # 5
        (76.964, 1.2, (1.883, 40.76)),
        (11.0, 4.782, None),
        (-16.239, 1.1, (1.72903, 54.04)),
        (24.458, 0.124, None),
        (19.498, 2.5, (1.92286, 18.9)),  # 10
        (202.369, d11, None),
        (10.124, 3.155, (1.497, 81.54)),
        (116.156, 0.5, None),
        (INF, 0.5, None),  # 14: stop
        (23.136, 2.605, (1.497, 81.61)),  # 15
        (-13.808, 0.8, (1.834, 37.16)),
        (-86.427, 0.3, None),
        (120.584, 2.02, (1.51633, 64.14)),
        (-15.324, d19, None),
        (21.397, 1.5, (1.801, 34.97)),  # 20
        (10.272, 2.054, None),
        (-19.0, 1.163, (1.53071, 55.69)),
        (-37.268, d23, None),
        (-87.836, 5.838, (1.4971, 81.56)),
        (-16.656, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9964744B2/example-5")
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
