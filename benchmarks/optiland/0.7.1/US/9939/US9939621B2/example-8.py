"""US9939621B2/example-8: zoom lens, 10 elements, 10.3 to 29.1 mm, f/3.56 to 5.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d13, d16, d18
    1: (10.3, 3.56, 38.5, 19.18, 1.002, 2.53, 12.861043),
    2: (19.073, None, None, 7.156, 4.723, 7.777, 12.84864),
    3: (29.1, 5.66, 15.7, 1.819, 8.893, 11.898, 12.857949),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.895e-05, -8.057e-08, 1.203e-09),
    2: (0.0, 1.352e-04, -2.937e-07, -1.567e-08),
    3: (0.0, -9.934e-05, 8.829e-07, -4.475e-09),
    4: (0.0, -2.433e-04, 2.518e-06, 1.027e-08),
    7: (0.0, -7.257e-05, -3.785e-07, 1.817e-08),
    16: (0.0, 1.393e-04, -4.903e-07, -1.723e-08),
    18: (0.0, -1.372e-05, 4.08e-08, -1.307e-09),
}  # fmt: skip


def rows(d6, d13, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (41.364, 0.8, (1.697, 55.46)),  # 1
        (10.676, 3.644, None),
        (92.728, 0.8, (1.623, 58.163)),
        (11.362, 0.3, None),
        (11.589, 2.116, (2.001, 25.458)),  # 5
        (17.859, d6, None),
        (19.709, 4.0, (1.498, 82.57)),
        (-10.373, 0.8, (1.593, 35.271)),
        (-17.799, 4.717, None),
        (INF, 3.881, None),  # 10: stop
        (14.096, 0.8, (1.702, 41.018)),
        (8.189, 2.4, (1.498, 82.57)),
        (-29.442, d13, None),
        (-173.316, 0.8, (1.532, 48.779)),
        (6.986, 1.0, (1.689, 31.16)),  # 15
        (9.416, d16, None),
        (-65.07, 2.43, (1.497, 81.558)),
        (-13.885, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9939621B2/example-8")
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
    lens = build(table, focal / (f_number or 4), angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
