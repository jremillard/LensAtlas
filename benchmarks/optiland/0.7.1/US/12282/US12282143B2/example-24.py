"""US12282143B2/example-24: zoom lens, 20 elements, 28.85 to 97.02 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d7, d18, d24, d29
    1: (28.85, 4.12, 44.8, 0.87, 45.44, 0.9, 33.74),
    2: (97.02, 4.12, None, 44.11, 2.2, 22.56, 12.08),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    8: (0.0, 3.4882438e-06, -2.7169241e-09, -2.5305178e-12, 1.4068794e-14, -6.0899205e-18, -1.0182235e-21, 7.1167516e-25, -5.9332385e-26, 7.1238844e-29),
    9: (0.0, -2.9937944e-06, 8.4185074e-09, -1.245785e-10, 4.6915128e-13, 3.7617535e-16, -8.9337561e-18, -1.2270801e-21, 1.7317488e-22, -3.6407281e-25),
    20: (0.0, -2.8324324e-06, 6.0240952e-09, -9.162296e-12, -1.1286556e-14, 1.0221356e-16, 4.7557399e-20, -1.8885114e-21, 5.3267816e-25, -5.0289019e-27),
    21: (0.0, 7.3389775e-06, 5.2378813e-09, -7.2434681e-12, 3.0388153e-14, -8.9355248e-18, -4.2204984e-19, -1.0596773e-22, -1.3806711e-24, -3.021547e-27),
    30: (0.0, -1.3570352e-07, 4.144767e-09, 1.0094276e-12, 3.3088383e-14, -9.2315951e-18, 4.6921589e-20, -3.2985625e-22, 1.6941024e-25, -3.6146927e-28),
    31: (0.0, 7.0100118e-07, 1.2618022e-09, 7.7394941e-12, -7.4124393e-16, 3.8222693e-17, -4.5116088e-24, -1.5079491e-26, -4.5631082e-25, 8.3539877e-29),
}  # fmt: skip


def rows(d7, d18, d24, d29):
    """Surfaces 1 to 39: radius, thickness, (index, Abbe number)."""
    return [
        (-477.8523, 3.1003, (1.89245, 23.74)),  # 1
        (207.8853, 9.706, (1.72355, 55.32)),
        (-291.2531, 0.0303, None),
        (172.2206, 4.2356, (1.8828, 39.72)),
        (430.219, 0.029, None),  # 5
        (85.0113, 4.8953, (1.90765, 37.24)),
        (136.6491, d7, None),
        (227.6511, 2.4991, (1.85135, 40.1)),
        (22.1195, 15.1087, None),
        (-26.2071, 1.501, (1.6956, 59.05)),  # 10
        (1623.3376, 0.576, None),
        (-292.181, 4.0602, (1.71874, 51.06)),
        (-37.5286, 1.5104, (1.52021, 76.89)),
        (148.0213, 0.0484, None),
        (99.7271, 4.229, (1.76742, 40.42)),  # 15
        (-64.9026, 0.0305, None),
        (148.4279, 1.5006, (1.5463, 72.88)),
        (101.9186, d18, None),
        (INF, 0.9995, None),  # 19: stop
        (37.8389, 6.5852, (1.4971, 81.56)),  # 20
        (-83.958, 5.0314, None),
        (76.0621, 1.3505, (1.91764, 33.95)),
        (32.271, 9.6585, (1.497, 81.61)),
        (-37.7707, d24, None),
        (-106.3143, 1.0007, (1.70499, 56.25)),  # 25
        (21.9619, 5.1295, (1.62956, 35.04)),
        (-52.0518, 0.0304, None),
        (-83.0183, 1.0008, (1.74832, 53.17)),
        (57.6793, d29, None),
        (-88.1978, 4.2657, (1.58313, 59.38)),  # 30
        (-40.0555, 0.0303, None),
        (134.2618, 8.8756, (1.54086, 69.28)),
        (-32.9139, 1.1187, None),
        (-29.8179, 2.3132, (1.9227, 31.97)),
        (191.8162, 2.9943, None),  # 35
        (119.2666, 11.047, (1.5163, 74.45)),
        (-39.5185, 13.7468, None),
        (INF, 4.8973, (1.51633, 64.05)),
        (INF, 36.7279, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12282143B2/example-24")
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
    # From surface 37, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[36:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
