"""US8213092B2/embodiment-4: zoom lens, 8 elements, 4.63 to 34.8 mm, f/2.32 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d13, d16, d18
    1: (4.63, 2.32, 35.47, 33.58, 2.8, 3.0, 2.02),
    2: (15.94, 3.92, 13.66, 5.9, 7.75, 7.89, 4.69),
    3: (34.8, 7.0, 6.35, 0.91, 16.47, 14.35, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1478.77, 1.3681e-04, -1.41587e-06, 7.02723e-09, -2.77548e-11),
    2: (-1.10984, 3.86968e-04, -1.24593e-06, 3.82518e-08, 8.937e-10),
    6: (-0.0839199, -6.60935e-05, 2.3419e-06, 4.23575e-10, 1.40642e-09),
    7: (-11593.5, -2.29947e-05, 3.17467e-06, 8.2863e-08, -1.02169e-09),
}  # fmt: skip


def rows(d4, d13, d16, d18):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (-162.863, 1.3, (1.8044, 39.6)),  # 1
        (7.102, 3.49, None),
        (13.662, 2.1, (1.92286, 18.9)),
        (27.056, d4, None),
        (INF, -0.6, None),  # 5: stop
        (10.394, 2.5, (1.7725, 49.6)),
        (-372.713, 0.38, None),
        (8.427, 2.75, (1.6968, 55.5)),
        (-34.261, 0.85, (2.0033, 28.3)),
        (6.1, 1.3, None),  # 10
        (32.425, 1.4, (1.65844, 50.9)),
        (-14.259, 0.0, None),
        (INF, d13, None),
        (-17.191, 0.6, (1.7725, 49.6)),
        (269.381, 0.2, None),  # 15
        (INF, d16, None),
        (14.955, 2.0, (1.6968, 55.5)),
        (-41.512, d18, None),
        (INF, 1.3, (1.51633, 64.1)),
        (INF, 0.64, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8213092B2/embodiment-4")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
