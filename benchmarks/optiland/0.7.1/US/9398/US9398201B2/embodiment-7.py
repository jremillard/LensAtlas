"""US9398201B2/embodiment-7: zoom lens, 17 elements, 12.48 to 67.198 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d27, d29, d31, d33
    1: (12.4801, 2.91218, 43.8372, 0.45, 15.6326, 8.0, 2.1, 4.726, 0.45, 13.826221),
    2: (28.9595, 2.91228, None, 19.6197, 5.2869, 3.0017, 3.7588, 8.6276, 6.608, 13.826524),
    3: (67.1984, 2.91205, None, 46.9149, 1.0, 1.5, 2.0921, 17.8921, 8.0798, 13.82755),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, 2.92295e-05, -2.77938e-07, 4.36039e-09, -2.86037e-11, 9.00389e-14, -1.0359e-16),
    7: (0.0, -1.21297e-06, -2.42077e-07, 2.98497e-09, 1.59841e-11, 0.0, 0.0),
    18: (0.0, 3.55443e-05, 5.69761e-08, -2.07667e-10, 1.7991e-12, 0.0, 0.0),
    24: (0.0, -3.23626e-05, 1.51506e-07, -2.18641e-09, 1.68982e-11, 0.0, 0.0),
    25: (0.0, -1.60795e-06, 1.63238e-07, -2.48749e-09, 1.93681e-11, 0.0, 0.0),
    32: (0.0, 2.66227e-06, 1.52082e-07, -4.23704e-10, 1.06768e-12, 0.0, 0.0),
    33: (0.0, 2.26701e-06, 8.25159e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d27, d29, d31, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (282.4489, 2.0, (1.84666, 23.8)),  # 1
        (93.7522, 5.9814, (1.72916, 54.7)),
        (-797.3161, 0.2, None),
        (61.5912, 4.7776, (1.72916, 54.7)),
        (155.1803, d5, None),  # 5
        (162.2749, 1.0, (1.80998, 40.9)),
        (12.9388, 8.721, None),
        (-14.3686, 0.7, (1.618, 63.4)),
        (-49.5927, 0.2, None),
        (128.2638, 2.6959, (1.92286, 20.9)),  # 10
        (-26.1971, 0.5446, None),
        (-19.9419, 0.7, (2.001, 29.1)),
        (-35.0392, d13, None),
        (INF, d14, None),  # 14: stop
        (25.1211, 2.6471, (2.001, 29.1)),  # 15
        (106.7934, 1.1406, None),
        (-84.1894, 1.0, (1.772, 50)),
        (77.8322, 0.2001, None),
        (21.1618, 6.4823, (1.497, 81.6)),
        (-26.5469, 0.2, None),  # 20
        (87.6996, 0.6, (1.80518, 25.5)),
        (12.7393, 3.1184, (1.437, 95.1)),
        (23.8664, 2.985, None),
        (20.775, 4.2282, (1.55332, 71.7)),
        (-42.9928, 0.8468, None),  # 25
        (110.3379, 1.6836, (1.497, 81.6)),
        (-78.9865, d27, None),
        (39.7565, 0.7, (1.713, 53.9)),
        (17.526, d29, None),
        (-107.4793, 0.8, (1.6968, 55.5)),  # 30
        (219.6861, d31, None),
        (80.3047, 3.4956, (1.68893, 31.1)),
        (-111.7682, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9398201B2/embodiment-7")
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
