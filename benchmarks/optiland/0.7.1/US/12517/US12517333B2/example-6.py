"""US12517333B2/example-6: zoom lens, 11 elements, 20.61 to 58.5 mm, f/4.64 to 6.49. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d13, d16, d19, d21, d23
    1: (20.61, 4.64, 50.829, 46.04, 2.3, 7.15, 9.71, 1.3, 10.49),
    2: (39.47, 5.88, None, 13.39, 4.06, 9.97, 5.12, 18.46, 11.09),
    3: (58.5, 6.49, None, 1.02, 5.83, 10.76, 2.57, 35.61, 11.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.47198e-05, -8.08847e-08, 1.65476e-10, -1.37297e-13, 3.16753e-17),
    4: (-8617.13, 1.91654e-05, -6.74993e-08, 7.58767e-11, 1.07307e-13, -2.66741e-16),
    14: (0.0, -9.45333e-06, 1.17313e-07, -6.37183e-12, 2.95045e-11, 0.0),
    20: (0.0, -1.23685e-04, 4.03138e-07, 6.98371e-10, -1.74137e-11, 5.43473e-14),
    21: (0.0, -1.34776e-04, 5.78897e-07, -1.36238e-09, -2.66916e-12, 1.50537e-14),
}  # fmt: skip


def rows(d6, d13, d16, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (91.05, 1.4, (1.63854, 55.4)),  # 1
        (22.276, 17.49, None),
        (-59.262, 2.8, (1.5311, 55.9)),
        (-858.745, 0.15, None),
        (46.234, 3.3, (1.92286, 20.9)),  # 5
        (79.048, d6, None),
        (21.043, 4.64, (1.804, 46.5)),
        (172.624, 2.15, None),
        (-5060.863, 4.0, (1.73037, 32.2)),
        (13.782, 0.37, None),  # 10
        (17.389, 4.12, (1.755, 52.3)),
        (-278.333, 1.71, None),
        (INF, d13, None),  # 13: stop
        (-66.256, 1.2, (1.82165, 24)),
        (-282.44, 3.65, None),  # 15
        (INF, d16, None),
        (-129.496, 4.64, (1.59522, 67.7)),
        (-13.532, 1.0, (1.72916, 54.7)),
        (-22.824, d19, None),
        (110.948, 2.98, (1.5311, 55.9)),  # 20
        (29.174, d21, None),
        (154.476, 2.41, (1.98612, 16.5)),
        (-14900.415, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12517333B2/example-6")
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
