"""US8019211B2/example-1: zoom lens, 15 elements, 7.204 to 13.607 mm, f/4.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d6, d10, d13, d14, d22, d27
    1: (7.2035, 4.05159, 33.1781, 4.6119, 22.8402, 4.1081, 6.573, 1.4352, 15.378436),
    2: (9.9014, 4.05132, None, 5.0002, 11.3397, 4.5451, 4.341, 5.6908, 15.379741),
    3: (13.6074, 4.05095, None, 5.1228, 3.8203, 4.5451, 2.9031, 11.0038, 15.380345),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -2.20089e-05, 3.94487e-07, -1.20833e-08, 0.0),
    27: (0.0, 2.10214e-05, 3.03842e-07, -5.1002e-09, 3.0351e-11),
}  # fmt: skip


def rows(d6, d10, d13, d14, d22, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (28.3815, 2.0, (1.8042, 46.5)),  # 1
        (18.0, 5.6038, None),
        (27.5195, 2.0, (1.8047, 41)),
        (15.7788, 4.7815, None),
        (38.0135, 1.2, (1.8042, 46.5)),  # 5
        (16.2764, d6, None),
        (-164.6434, 1.2, (1.54811, 63.4)),
        (28.2432, 0.2, None),
        (17.9873, 2.4342, (1.84666, 23.8)),
        (26.4606, d10, None),  # 10
        (62.3067, 2.1942, (1.64437, 40)),
        (-11.8084, 1.025, (1.7058, 38.8)),
        (-25.9351, d13, None),
        (INF, d14, None),  # 14: stop
        (79.2053, 0.7, (1.84666, 23.8)),  # 15
        (17.2334, 3.3196, (1.54985, 46.2)),
        (-18.0146, 1.6006, None),
        (-9.0093, 0.8, (1.50808, 68.3)),
        (229.7473, 3.4147, (1.497, 81.6)),
        (-10.9634, 0.2, None),  # 20
        (64.9817, 2.6155, (1.497, 81.6)),
        (-30.5205, d22, None),
        (49.0689, 2.1615, (1.497, 81.6)),
        (-93.0523, 1.0, (1.79424, 35.1)),
        (15.6752, 1.6143, None),  # 25
        (30.4063, 3.5468, (1.525, 70.3)),
        (-27.755, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8019211B2/example-1")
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
