"""US8934177B2/embodiment-8: zoom lens, 14 elements, 41.201 to 169.752 mm, f/4.12 to 5.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d10, d19, d21, d23, d25
    1: (41.2009, 4.12045, 15.0713, 1.2771, 29.0966, 2.5752, 22.8367, 1.5, 15.051297),
    2: (83.6385, 4.94434, None, 16.2363, 14.1374, 6.5702, 16.3131, 4.0286, 15.050796),
    3: (169.7522, 5.7688, None, 29.2344, 1.1393, 2.6025, 15.6434, 8.666, 15.04881),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.43612e-05, -3.6248e-08, -7.2357e-10, -1.72076e-11),
    12: (0.0, 5.11168e-06, 6.26978e-08, -3.69572e-09, 3.28797e-12),
    17: (0.0, -2.56446e-05, 1.59804e-07, -6.31554e-09, 6.06385e-11),
}  # fmt: skip


def rows(d5, d10, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (52.4676, 4.1594, (1.48749, 70.4)),  # 1
        (-407.6453, 0.15, None),
        (38.2306, 1.0, (1.85026, 32.3)),
        (25.2051, 5.0, (1.497, 81.6)),
        (129.439, d5, None),  # 5
        (2778.0475, 0.8, (1.8061, 33.3)),
        (13.086, 2.7552, (1.94595, 18)),
        (25.6889, 1.8307, None),
        (-42.5526, 0.7, (1.8042, 46.5)),
        (86.7089, d10, None),  # 10
        (17.8312, 4.4636, (1.73077, 40.5)),
        (-576.2803, 1.5, None),
        (INF, 1.8119, None),  # 13: stop
        (47.0886, 0.8, (1.90366, 31.3)),
        (12.2952, 3.2515, (1.48749, 70.4)),  # 15
        (32.6625, 1.6, None),
        (21.112, 4.7808, (1.58913, 61.3)),
        (-20.4836, 0.7, (1.76182, 26.6)),
        (-32.1052, d19, None),
        (41.2081, 0.7, (1.7725, 49.6)),  # 20
        (15.9664, d21, None),
        (-25.7046, 0.8, (1.8042, 46.5)),
        (150.2981, d23, None),
        (48.8045, 3.8602, (1.84666, 23.8)),
        (-62.3965, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8934177B2/embodiment-8")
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
