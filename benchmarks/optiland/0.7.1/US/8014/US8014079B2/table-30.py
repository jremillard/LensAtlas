"""US8014079B2/table-30: zoom lens, 9 elements, 4.733 to 34.728 mm, f/3.21 to 6.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d15, d17, d19
    1: (4.7328, 3.21434, 40.686, 0.33, 10.5677, 4.2303, 4.4542, 0.51302),
    2: (12.8278, 4.54698, None, 6.4862, 4.6157, 10.6474, 4.3871, 0.548727),
    3: (34.7285, 6.09156, None, 12.3667, 0.89, 17.9842, 2.75, 0.608886),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 1.21907e-05, 3.74595e-07, -3.21598e-08, 1.2483e-09, -2.30303e-11, 1.61103e-13),
    5: (0.0, -3.95422e-04, -6.72308e-05, 1.49718e-05, -1.83662e-06, 1.03246e-07, -2.43887e-09),
    11: (0.0, -1.20975e-03, 6.77348e-05, -3.25317e-05, 4.71109e-06, 2.09095e-07, -6.47252e-08),
    12: (0.0, 8.41212e-04, 2.10864e-04, -7.78307e-05, 1.33614e-05, -3.80272e-07, -6.17202e-08),
    16: (0.0, 1.10298e-03, -8.78743e-05, 3.90375e-06, -9.32794e-08, 0.0, 0.0),
    17: (0.0, 1.40125e-03, -1.15319e-04, 4.35142e-06, -9.14863e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (18.1713, 0.65, (1.84666, 23.8)),  # 1
        (12.2277, 2.9893, (1.68863, 52.8)),
        (-212.5029, d3, None),
        (-355.7561, 0.3, (1.8047, 41)),
        (4.5431, 2.6749, None),  # 5
        (-12.8317, 0.3, (1.816, 46.6)),
        (74.1805, 0.2405, None),
        (14.454, 1.0126, (1.94595, 18)),
        (-110.0957, d9, None),
        (INF, 0.3, None),  # 10: stop
        (4.5429, 2.4643, (1.51835, 70.3)),
        (-11.5578, 0.1, None),
        (5.4599, 0.7651, (1.618, 63.4)),
        (7.7538, 0.4, (1.84666, 23.8)),
        (3.4599, d15, None),  # 15
        (15.1998, 1.5373, (1.58332, 59.1)),
        (-45.541, d17, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8014079B2/table-30")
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
