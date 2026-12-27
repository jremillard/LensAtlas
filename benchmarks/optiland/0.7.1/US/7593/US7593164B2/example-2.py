"""US7593164B2/example-2: zoom lens, 12 elements, 5.045 to 58.729 mm, f/2.85 to 3.75. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d24
    1: (5.045, 2.85, 38.686, 0.5, 23.8547, 2.0, 3.09, 1.200936),
    2: (17.457, 3.664, None, 13.8678, 9.2381, 3.9979, 5.8834, 1.201477),
    3: (58.729, 3.754, None, 24.8824, 0.7, 4.1111, 6.3599, 1.201322),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.0, -4.2538e-03, 2.6299e-04, -1.5905e-05, 5.7811e-07),
    20: (0.0, -6.5216e-03, 2.4943e-04, -2.5208e-05, -1.795e-07),
    21: (0.0, 6.9931e-04, 3.7076e-05, -1.2668e-06, 2.1961e-08),
    22: (0.0, 6.1255e-04, 2.3777e-05, 1.9083e-07, -3.1664e-09),
}  # fmt: skip


def rows(d5, d11, d18, d20, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (46.462, 1.5, (1.84666, 23.78)),  # 1
        (27.76, 5.65, (1.48749, 70.45)),
        (510.613, 0.1, None),
        (27.019, 3.55, (1.72916, 54.66)),
        (87.367, d5, None),  # 5
        (66.657, 0.9, (1.883, 40.8)),
        (9.073, 4.6, None),
        (-25.018, 0.7, (1.713, 53.93)),
        (11.568, 0.993, None),
        (13.519, 2.4, (1.92286, 20.88)),  # 10
        (49.92, d11, None),
        (25.934, 1.5, (1.816, 46.55)),
        (-50.512, 0.3, None),
        (INF, 0.87, None),  # 14: stop
        (11.524, 2.5, (1.62004, 36.3)),  # 15
        (-8.716, 2.0, (1.8061, 33.27)),
        (5.329, 3.8, (1.6935, 53.31)),
        (-13.644, d18, None),
        (7.864, 1.0, (1.607, 27.1)),
        (3.523, d20, None),  # 20
        (15.538, 3.9, (1.53048, 55.72)),
        (-14.663, 2.52, None),
        (INF, 1.1, (1.5168, 64.2)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7593164B2/example-2")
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
