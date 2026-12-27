"""US12809140B2/example-6: zoom lens, 17 elements, 48.4 to 127.75 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d20, d25, d27
    1: (48.4, 2.88, 1.9964, 15.9958, 1.9998, 10.6824, 19.0371),
    2: (74.51, 2.88, 33.9897, 11.3186, 2.5127, 7.9296, 20.3507),
    3: (127.75, 2.88, 58.0008, 2.9825, 4.8252, 4.9936, 20.493),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    6: (0.0, 3.8170767e-06, -1.0198135e-08, 3.5922721e-11, -5.0632169e-14, 1.3370332e-16, -3.5144097e-19, -2.4779299e-21),
    7: (0.0, 5.5161992e-06, -1.2674578e-08, 2.8426706e-11, -1.48873e-14, 6.1475624e-16, -3.9548513e-18, 4.4173109e-21),
    11: (0.0, -3.3975537e-06, 1.0697476e-08, -1.2438789e-11, 7.3972724e-13, -1.9724724e-16, -2.738022e-17, 7.7027669e-20),
    12: (0.0, -7.3012835e-06, 2.2716037e-08, 9.1136304e-12, -2.3704049e-13, 2.3661182e-16, 4.8500076e-18, -1.8532897e-20),
    14: (0.0, -1.6582735e-05, 9.2186602e-09, -3.9054977e-12, -2.9483025e-13, 2.5938195e-16, -4.4691973e-20, -1.6563025e-20),
    15: (0.0, 1.1359723e-05, 1.4519771e-08, 1.8972285e-12, 4.3717048e-14, -2.35451e-16, -1.856592e-18, -9.5131787e-21),
    26: (0.0, -1.7289072e-06, -4.5132882e-09, 2.111389e-11, 7.9345408e-14, -6.2909109e-16, 8.5561676e-19, 4.7507871e-22),
    27: (0.0, 7.9095895e-07, -8.568082e-09, 4.9360905e-11, -2.9528224e-14, -5.7766478e-16, 1.8058743e-18, -1.6022256e-21),
}  # fmt: skip


def rows(d5, d12, d20, d25, d27):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (101.6298, 2.2498, (1.9011, 27.06)),  # 1
        (62.807, 7.0198, (1.497, 81.54)),
        (243.4924, 0.1998, None),
        (73.6249, 6.7998, (1.43875, 94.66)),
        (-29119.8134, d5, None),  # 5
        (-262.5447, 2.5002, (1.82115, 24.06)),
        (-53.0492, 0.9998, None),
        (-66.6483, 1.31, (1.64, 60.08)),
        (22.383, 3.4998, (1.84666, 23.78)),
        (36.4729, 10.2039, None),  # 10
        (-27.4716, 1.0998, (1.58913, 61.25)),
        (111.168, d12, None),
        (INF, 1.2998, None),  # 13: stop
        (44.1708, 5.8515, (1.4971, 81.56)),
        (-34.9462, 0.1998, None),  # 15
        (57.1727, 10.01, (1.43875, 94.66)),
        (-25.7053, 0.9998, (2.1042, 17.02)),
        (-28.7137, 0.1, None),
        (-53.9354, 2.9998, (1.497, 81.54)),
        (-33.291, d20, None),  # 20
        (519.5504, 3.8617, (2.0509, 26.94)),
        (-39.9331, 0.9598, (1.80809, 22.76)),
        (30.9582, 4.3414, None),
        (-42.0002, 0.9998, (2.0509, 26.94)),
        (161.1021, d25, None),  # 25
        (61.5389, 4.4998, (2.00178, 19.32)),
        (-67.852, d27, None),
        (-36.0237, 3.5099, (1.5168, 64.2)),
        (-21.425, 1.0002, (2.00272, 19.32)),
        (-35.7475, 18.3015, None),  # 30
        (INF, 2.85, (1.54763, 54.98)),
        (INF, 1.0084, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809140B2/example-6")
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
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
print(json.dumps(out))
