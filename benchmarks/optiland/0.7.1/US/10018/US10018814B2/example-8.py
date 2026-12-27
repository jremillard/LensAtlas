"""US10018814B2/example-8: zoom lens, 15 elements, 16.48 to 58.2 mm, f/2.88 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d9, d18, d20, d28
    1: (16.48, 2.88, 40.8, 1.0, 20.211, 3.0, 2.763, 13.038),
    2: (34.52, 4.0, None, 13.111, 6.075, 4.0, 7.962, 26.069),
    3: (58.2, 4.6, None, 25.0, 1.169, 12.524, 10.565, 33.683),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.63019e-05, 2.0387e-07, -6.42078e-10, -2.02412e-11),
    7: (0.0, -6.2369e-05, 3.31714e-07, -2.89054e-09, 0.0),
    10: (0.0, -3.57796e-05, -1.16911e-08, 2.44047e-10, -3.29234e-12),
    16: (0.0, 3.71472e-05, 4.0958e-08, 1.14439e-10, -6.41586e-14),
    21: (0.0, -6.1592e-05, -4.51551e-07, 1.01307e-08, -4.84337e-11),
    22: (0.0, -6.60557e-05, -7.74103e-07, 2.02734e-08, -1.2633e-10),
    24: (0.0, -8.16006e-06, 2.18577e-07, -6.23271e-09, 4.73302e-11),
}  # fmt: skip


def rows(d3, d9, d18, d20, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (52.01929, 1.5, (1.94594, 18)),  # 1
        (38.70649, 6.705, (1.804, 46.6)),
        (208.84711, d3, None),
        (54.86747, 1.0, (1.804, 46.6)),
        (10.90252, 9.493, None),  # 5
        (-29.74452, 1.0, (1.72903, 54)),
        (85.46789, 0.533, None),
        (62.70343, 2.179, (1.94594, 18)),
        (-203.90514, d9, None),
        (52.30971, 3.2, (1.72903, 54)),  # 10
        (-35.75411, 1.8, None),
        (INF, 1.5, None),  # 12: stop
        (47.59945, 3.6, (1.48749, 70.3)),
        (54.0, 1.0, (1.78472, 25.6)),
        (25.22974, 1.2, None),  # 15
        (51.22589, 1.186, (1.72903, 54)),
        (14.51681, 6.03, (1.49782, 82.6)),
        (-19.84549, d18, None),
        (35.07568, 1.811, (1.49782, 82.6)),
        (102.41627, d20, None),  # 20
        (44.70967, 2.605, (1.55332, 71.7)),
        (-956.47865, 1.5, None),
        (-53.34248, 1.0, (1.8208, 42.7)),
        (23.47902, 4.995, None),
        (35.66383, 3.53, (1.59319, 67.9)),  # 25
        (-477.30582, 7.997, None),
        (69.46909, 4.2, (1.48749, 70.3)),
        (-64.23027, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10018814B2/example-8")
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
