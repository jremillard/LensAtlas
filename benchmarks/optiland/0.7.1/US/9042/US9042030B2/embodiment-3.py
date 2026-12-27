"""US9042030B2/embodiment-3: zoom lens, 12 elements, 24.72 to 67.9 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d19, d21, d23
    1: (24.72, 4.1, 0.8, 22.44, 5.86, 5.58, 22.065575),
    2: (47.0, 4.1, 15.69, 7.35, 3.59, 7.84, 35.911967),
    3: (67.9, 4.1, 26.16, 2.16, 2.0, 9.44, 45.746766),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (9.399, 5.0545e-06, -1.9085e-08, 1.4671e-11, 1.2449e-14),
    5: (0.0, -2.643e-06, 6.2786e-09, -1.484e-10, -9.8534e-13),
    11: (0.0, -1.7333e-06, -4.3031e-07, 5.3145e-09, -1.9092e-11),
    12: (0.0, 1.3809e-06, -5.7456e-07, 7.7232e-09, -3.1256e-11),
    14: (0.0, -6.4561e-07, 1.9499e-07, -3.0532e-09, 1.6155e-11),
    18: (0.0, -2.0025e-05, 6.1888e-08, -7.0364e-10, 4.4094e-13),
    19: (0.0, 1.5915e-06, 5.6216e-08, -1.0189e-09, 1.1571e-12),
    20: (0.0, -2.7694e-06, 1.7991e-07, -3.24e-09, 1.305e-11),
    21: (0.0, -3.7192e-06, 1.0869e-07, -2.4497e-09, 1.009e-11),
}  # fmt: skip


def rows(d3, d9, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (57.18, 1.9, (1.84666, 23.78)),  # 1
        (44.43, 9.83, (1.618, 63.39)),
        (820.41, d3, None),
        (373.87, 1.2, (1.88202, 37.22)),
        (16.47, 7.88, None),  # 5
        (-79.42, 0.8, (1.7725, 49.62)),
        (557.23, 0.4, None),
        (38.58, 3.8, (1.94595, 17.98)),
        (260.63, d9, None),
        (INF, 1.5, None),  # 10: stop
        (24.33, 2.18, (1.88202, 37.22)),
        (60.38, 2.84, None),
        (286.45, 1.74, (1.7725, 49.47)),
        (-80.58, 3.4, None),
        (-38.17, 0.9, (1.7552, 27.53)),  # 15
        (15.33, 4.73, (1.497, 81.61)),
        (-47.62, 3.36, None),
        (38.52, 5.32, (1.73077, 40.5)),
        (-27.97, d19, None),
        (134.26, 0.8, (1.7725, 49.47)),  # 20
        (24.5, d21, None),
        (-600.62, 2.0, (1.48749, 70.44)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9042030B2/embodiment-3")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
