"""US8736968B2/example-5: zoom lens, 19 elements, 28.8 to 291.9 mm, f/3.6 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d22, d27, d34
    1: (28.8, 3.6, 38.15, 2.226, 31.0, 1.523, 6.332, 38.666384),
    2: (100.0, 5.4, None, 38.148, 14.096, 5.269, 2.586, 65.895809),
    3: (291.9, 5.9, None, 64.584, 1.917, 6.049, 1.806, 78.368923),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-2.0, 1.2946e-06, 6.9345e-09, -7.3236e-11, 2.8299e-13, -2.9971e-16),
    26: (-0.8237, -1.5504e-06, 1.8584e-08, 0.0, 0.0, 0.0),
    33: (0.0, -4.8013e-06, -2.8757e-09, 8.0066e-11, -2.4817e-13, 0.0),
}  # fmt: skip


def rows(d5, d13, d22, d27, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (124.2669, 1.0, (1.85026, 32.35)),  # 1
        (65.63, 10.06, (1.49782, 82.56)),
        (-11797.766, 0.1, None),
        (69.1189, 6.568, (1.59319, 67.87)),
        (585.6642, d5, None),  # 5
        (112.841, 1.0, (1.76684, 46.82)),
        (17.9479, 7.242, None),
        (-46.5542, 1.0, (1.816, 46.63)),
        (66.1042, 0.1, None),
        (34.803, 4.801, (1.84666, 23.77)),  # 10
        (-39.9905, 1.014, None),
        (-27.6099, 1.0, (1.83481, 42.72)),
        (1177.0768, d13, None),
        (INF, 0.5, None),  # 14: stop
        (45.909, 3.5, (1.755, 52.29)),  # 15
        (-58.7912, 0.1, None),
        (35.0034, 4.5, (1.49782, 82.56)),
        (-35.3849, 1.0, (1.79504, 28.69)),
        (65.258, 0.1, None),
        (28.8329, 1.871, (1.816, 46.63)),  # 20
        (15.4357, 6.462, (1.51742, 52.32)),
        (-87.3182, d22, None),
        (-117.6399, 1.0, (1.7725, 49.61)),
        (16.7518, 3.0, (1.85026, 32.35)),
        (51.4655, 4.628, None),  # 25
        (-24.4461, 1.2, (1.713, 53.89)),
        (-58.2076, d27, None),
        (73.177, 5.5, (1.60311, 60.68)),
        (-24.7896, 0.166, None),
        (91.8843, 6.791, (1.51823, 58.89)),  # 30
        (-18.6935, 1.0, (1.816, 46.63)),
        (-48.9134, 1.917, None),
        (-24.2966, 1.0, (1.8208, 42.71)),
        (-56.378, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8736968B2/example-5")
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
