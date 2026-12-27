"""US8867145B2/embodiment-2: zoom lens, 12 elements, 14.399 to 40.518 mm, f/3.62 to 5.76. Optiland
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
    1: (14.3988, 3.61905, 39.8048, 0.4, 3.6995, 11.3221, 22.412557),
    2: (24.1535, 4.6735, None, 7.0992, 3.1356, 5.6721, 31.223066),
    3: (40.518, 5.75507, None, 14.9969, 4.0995, 1.6, 42.538168),
}

ASPHERES = {  # surface: K, A4, A6, A8
    21: (0.0, -2.02386e-04, 1.6065e-06, 2.25837e-08),
    22: (0.0, -1.85067e-04, 1.44344e-06, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (34.8164, 1.2, (1.84666, 23.8)),  # 1
        (25.0484, 5.7658, (1.58913, 61.3)),
        (-4281.8026, d3, None),
        (36.492, 0.7, (1.7725, 49.6)),
        (11.6337, 3.9474, None),  # 5
        (-57.6933, 0.7, (1.83481, 42.7)),
        (12.3146, 1.8499, None),
        (15.6621, 3.2811, (1.84666, 23.8)),
        (-73.3744, d9, None),
        (-23.9944, 0.7, (1.8061, 40.7)),  # 10
        (-303.0027, d11, None),
        (252.0027, 1.454, (1.6968, 55.5)),
        (-50.9381, 1.5, None),
        (INF, 0.5, None),  # 14: stop
        (16.3683, 3.1447, (1.713, 53.9)),  # 15
        (-13.1258, 0.7, (1.8061, 33.3)),
        (216.7887, 5.1543, None),
        (28.7068, 0.7, (1.713, 53.9)),
        (8.0254, 5.9113, (1.48749, 70.4)),
        (-18.7727, 2.8697, None),  # 20
        (-13.2799, 1.5, (1.52996, 55.8)),
        (-18.4136, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8867145B2/embodiment-2")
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
