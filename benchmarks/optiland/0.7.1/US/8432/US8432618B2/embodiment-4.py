"""US8432618B2/embodiment-4: zoom lens, 11 elements, 4.75 to 82.712 mm, f/2.93 to 4.68. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d20, d22
    1: (4.75, 2.92538, 38.8123, 0.6, 28.4388, 5.5127, 5.7566, 0.915401),
    2: (30.0037, 3.79111, None, 21.4842, 4.4953, 6.3659, 13.5544, 0.894113),
    3: (82.7116, 4.68441, None, 29.6706, 2.1, 20.5383, 3.8548, 0.889164),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.87746e-05, -3.0682e-07, -5.84784e-09, 4.01084e-11),
    7: (0.0, 5.80741e-05, -2.07929e-06, 2.10065e-07, -4.58775e-09),
    15: (0.0, -5.65776e-04, -1.2432e-05, -8.87354e-07, 4.47878e-09),
    18: (0.0, -1.847e-05, 1.80779e-06, -2.90134e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (55.61903, 1.15, (1.84666, 23.8)),  # 1
        (33.97817, 5.331, (1.497, 81.6)),
        (-419.228, 0.15, None),
        (29.06281, 3.4, (1.72916, 54.7)),
        (71.02901, d5, None),  # 5
        (196.8307, 1.4, (1.8047, 41)),
        (7.37979, 4.0, None),
        (-32.15681, 0.8, (1.7725, 49.6)),
        (14.08029, 0.8624, None),
        (14.69836, 2.1, (1.92286, 20.9)),  # 10
        (269.3819, d11, None),
        (INF, 1.2, None),  # 12: stop
        (6.33147, 2.0, (1.497, 81.6)),
        (108.6357, 2.6, None),
        (13.05271, 1.7, (1.80359, 40.8)),  # 15
        (-10.76513, 0.45, (1.90366, 31.3)),
        (9.64478, d17, None),
        (16.26487, 2.9, (1.60602, 57.4)),
        (-13.78007, 0.55, (1.68893, 31.2)),
        (-52.86986, d20, None),  # 20
        (INF, 0.9, (1.51633, 64)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8432618B2/embodiment-4")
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
