"""US8120850B2/example-5: zoom lens, 17 elements, 14.571 to 135.194 mm, f/4.16 to 5.83. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d31, d33
    1: (14.5708, 4.16329, 38.9333, 0.7, 2.9897, 20.1533, 9.4309, 2.777474),
    2: (44.3848, 4.96539, None, 21.5452, 3.4834, 9.3395, 26.945, 2.840443),
    3: (135.1938, 5.82732, None, 40.003, 7.0416, 2.4926, 40.6978, 2.812658),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.29469e-05, -2.04795e-08, -2.6987e-10, 1.82078e-12, -4.05694e-15),
    12: (0.0, -5.27193e-05, 1.8447e-06, -2.6959e-08, 2.0979e-10, -3.43788e-13),
    13: (0.0, -4.85338e-05, 1.64899e-06, -2.62063e-08, 2.03012e-10, 0.0),
    15: (0.0, -1.3037e-06, 1.15937e-07, 1.237e-09, 1.54415e-10, 0.0),
    16: (0.0, 7.66841e-05, 1.1121e-07, 2.03485e-09, 1.99005e-10, 0.0),
    28: (0.0, -1.11851e-07, 1.14428e-06, -5.01498e-08, 1.1652e-09, -1.00877e-11),
}  # fmt: skip


def rows(d5, d11, d13, d31, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (78.0543, 1.5, (1.84666, 23.8)),  # 1
        (47.8609, 7.82, (1.497, 81.6)),
        (-2811.6983, 0.15, None),
        (45.2212, 5.58, (1.58913, 61.3)),
        (159.805, d5, None),  # 5
        (76.2271, 1.5, (1.8061, 40.7)),
        (11.4872, 6.4985, None),
        (-25.3444, 0.8, (1.8042, 46.5)),
        (-144.4485, 0.2727, None),
        (26.8753, 3.55, (1.94595, 18)),  # 10
        (-79.3789, d11, None),
        (-22.5226, 1.1, (1.8061, 40.7)),
        (111.6551, d13, None),
        (INF, 0.9003, None),  # 14: stop
        (15.7244, 3.34, (1.6935, 53.2)),  # 15
        (-97.7948, 0.5357, None),
        (15.9167, 2.6, (1.69962, 55.3)),
        (121.5586, 0.7, (2.00069, 25.5)),
        (13.5896, 1.1301, None),
        (39.5883, 3.88, (1.497, 81.6)),  # 20
        (-16.9733, 1.5686, None),
        (271.6774, 3.45, (1.84666, 23.8)),
        (-14.9572, 0.7, (1.83481, 42.7)),
        (17.3419, 2.5259, None),
        (52.6519, 2.63, (1.497, 81.6)),  # 25
        (-63.4734, 1.5942, None),
        (-14.3477, 1.1, (1.8061, 40.7)),
        (-25.3354, 0.15, None),
        (21.815, 5.47, (1.497, 81.6)),
        (-19.4075, 0.7, (1.7725, 49.6)),  # 30
        (-49.4021, d31, None),
        (INF, 4.2, (1.5168, 64.2)),
        (INF, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8120850B2/example-5")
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
