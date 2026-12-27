"""US8867145B2/embodiment-1: zoom lens, 12 elements, 14.401 to 40.524 mm, f/3.62 to 5.71. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d22
    1: (14.4006, 3.62154, 39.8141, 0.4, 4.2923, 11.8713, 24.098818),
    2: (24.1581, 4.6473, None, 7.7101, 3.6969, 6.1526, 32.834354),
    3: (40.5238, 5.71166, None, 15.6769, 4.6923, 1.6, 44.274686),
}

ASPHERES = {  # surface: K, A4, A6, A8
    18: (0.0, 1.33886e-04, 3.2457e-06, -7.64286e-08),
    19: (0.0, 1.15737e-04, 3.02082e-06, -8.18542e-08),
}  # fmt: skip


def rows(d3, d9, d11, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (33.0803, 1.2, (1.84666, 23.8)),  # 1
        (24.3599, 5.6319, (1.58913, 61.3)),
        (600.0, d3, None),
        (48.8556, 0.7, (1.7725, 49.6)),
        (8.6705, 4.654, None),  # 5
        (-284.5624, 0.7, (1.8042, 46.5)),
        (17.2295, 0.5394, None),
        (14.0087, 2.969, (1.84666, 23.8)),
        (124.0383, d9, None),
        (-28.8059, 0.7, (1.7725, 49.6)),  # 10
        (-96.3641, d11, None),
        (320.7614, 1.4746, (1.6968, 55.5)),
        (-49.6244, 1.95, None),
        (INF, 0.9, None),  # 14: stop
        (16.6481, 3.2012, (1.6968, 55.5)),  # 15
        (-14.4752, 0.7, (1.8061, 33.3)),
        (80.1865, 6.2432, None),
        (-81.8749, 1.5, (1.5436, 56)),
        (-32.8802, 2.9423, None),
        (21.6061, 4.6933, (1.5168, 64.2)),  # 20
        (-8.33, 0.7, (1.713, 53.9)),
        (-132.1018, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8867145B2/embodiment-1")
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
