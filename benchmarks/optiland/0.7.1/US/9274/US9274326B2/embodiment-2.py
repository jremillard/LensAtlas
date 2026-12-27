"""US9274326B2/embodiment-2: zoom lens, 8 elements, 3.342 to 15.612 mm, f/3.06 to 7.19. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14, d18
    1: (3.342, 3.05834, 33.9207, 10.5789, 2.2918, 1.6082, 0.488074),
    2: (7.2113, 4.37173, None, 3.7407, 5.0442, 2.3135, 0.539164),
    3: (15.6116, 7.19304, None, 0.5, 11.1166, 3.3623, 0.504844),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -5.91053e-03, 4.63798e-04, -1.7494e-05, 2.80931e-07, -1.12497e-09, 0.0, 0.0),
    4: (0.0, -6.3544e-03, 4.88135e-04, -1.43335e-05, 2.88384e-08, 0.0, 0.0, 0.0),
    5: (0.0, -9.12399e-04, 1.35279e-04, -9.31433e-06, 3.43006e-07, -2.7018e-08, 1.45751e-09, -2.37096e-11),
    6: (0.0, -1.202e-03, 1.87008e-04, -1.66621e-05, 4.91911e-07, -1.88264e-09, 0.0, 0.0),
    11: (0.0, -2.66376e-03, -1.25721e-03, 1.04137e-04, -6.08179e-05, 9.47513e-07, 0.0, 0.0),
    12: (0.0, 8.50004e-03, -4.77807e-04, -1.92535e-04, -6.07938e-07, -7.59309e-20, 0.0, 0.0),
    13: (0.0, -1.18707e-02, 1.92585e-03, -1.29997e-04, 3.70505e-06, 3.4251e-17, 0.0, 0.0),
    14: (0.0, -1.36776e-02, 1.99858e-03, -1.25367e-04, 3.31774e-06, -3.97699e-17, 0.0, 0.0),
    15: (0.0, -3.50205e-03, 2.12501e-04, 2.63673e-06, -2.15279e-07, 0.0, 0.0, 0.0),
    16: (0.0, -1.48131e-03, -1.18044e-04, 2.00534e-05, -5.58704e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (16.9688, 0.3, (1.883, 40.8)),  # 1
        (5.5501, 3.0835, None),
        (14.2926, 0.3, (1.8047, 41)),
        (4.9895, 0.713, None),
        (6.7134, 1.2139, (2.102, 16.8)),  # 5
        (10.3648, d6, None),
        (INF, -0.2, None),  # 7: stop
        (3.4918, 2.2864, (1.59282, 68.6)),
        (-31.7307, 0.3, (1.92286, 20.9)),
        (12.5586, 0.6349, None),  # 10
        (3.6622, 1.3852, (1.52996, 55.8)),
        (5.7424, d12, None),
        (155.4956, 0.6, (1.52996, 55.8)),
        (9.2192, d14, None),
        (14.2904, 1.4981, (1.52996, 55.8)),  # 15
        (-102.1173, 0.31, None),
        (INF, 0.6, (1.5168, 64.2)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9274326B2/embodiment-2")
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
