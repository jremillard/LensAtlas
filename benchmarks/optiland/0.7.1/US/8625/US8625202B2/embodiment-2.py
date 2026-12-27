"""US8625202B2/embodiment-2: zoom lens, 12 elements, 14.563 to 43.436 mm, f/3.64 to 5.83. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d14, d19, d21, d23
    1: (14.5633, 3.64091, 39.1923, 0.4955, 14.8795, 10.1503, 2.6746, 2.7349, 14.250982),
    2: (25.2004, 5.32805, None, 6.5745, 8.8006, 4.3836, 7.912, 3.2642, 14.253135),
    3: (43.4357, 5.82603, None, 12.0832, 3.2922, 0.5288, 10.9831, 4.0478, 14.254361),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-1.0, 5.78173e-06, 8.32865e-08, -8.92429e-10, 6.70059e-12, -2.44068e-14, 3.74343e-17),
    13: (-1.0, -2.43435e-05, -1.58424e-07, -1.2534e-08, 3.20084e-10, 0.0, 0.0),
    20: (-1.0, -6.98266e-05, 1.33045e-06, -6.62481e-09, -1.59403e-11, 0.0, 0.0),
    22: (8.79472, -4.90072e-04, -1.0223e-06, -5.16888e-09, -3.92412e-10, 0.0, 0.0),
    23: (-1.0, -5.75455e-04, 6.81282e-07, -3.38259e-09, -1.17658e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d14, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (34.8727, 1.2, (1.84666, 23.8)),  # 1
        (22.7502, 0.2837, (1.51345, 49.9)),
        (25.0745, 0.2, None),
        (20.2, 6.4118, (1.7725, 49.6)),
        (323.1343, d5, None),  # 5
        (60.2728, 0.6, (2.001, 29.1)),
        (9.0664, 3.5008, None),
        (97.529, 0.5, (1.6968, 55.5)),
        (14.9994, 0.9567, None),
        (13.0399, 1.8556, (1.94595, 18)),  # 10
        (27.5492, d11, None),
        (INF, 0.65, None),  # 12: stop
        (41.9723, 1.1812, (1.60602, 57.4)),
        (-41.0174, d14, None),
        (20.7804, 2.5879, (1.58913, 61.3)),  # 15
        (-32.6261, 0.2302, None),
        (15.6781, 3.0935, (1.6968, 55.5)),
        (-26.8685, 0.5, (1.90366, 31.3)),
        (11.3869, d19, None),
        (557.7549, 2.0844, (1.58332, 59.1)),  # 20
        (-21.1995, d21, None),
        (145.4139, 1.3538, (1.5436, 56)),
        (26.7831, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8625202B2/embodiment-2")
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
