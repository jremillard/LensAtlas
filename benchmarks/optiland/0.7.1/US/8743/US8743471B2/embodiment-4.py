"""US8743471B2/embodiment-4: zoom lens, 9 elements, 14.49 to 40.531 mm, f/3.64 to 5.82. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (14.49, 3.64026, 40.351, 21.4345, 2.0157, 5.7087, 14.198007),
    2: (24.234, 5.61666, None, 8.2733, 6.2285, 6.678, 14.197976),
    3: (40.5305, 5.8241, None, 0.6, 12.6194, 9.1882, 14.19768),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 7.32553e-05, -2.96916e-06, 4.30005e-08, -3.53159e-10, 0.0, 0.0),
    4: (0.0, 3.22844e-05, -2.91391e-06, 3.77275e-08, -2.93792e-10, 0.0, 0.0),
    7: (0.0, -3.66178e-05, 1.19556e-06, -5.26568e-08, 6.82463e-10, 0.0, 0.0),
    8: (0.0, 3.52145e-05, 9.19306e-07, -4.75489e-08, 6.62628e-10, 0.0, 0.0),
    15: (0.0, 1e-04, -7.26102e-06, 1.52788e-07, 4.07714e-10, 0.0, 0.0),
    16: (0.0, 1.01829e-04, -6.25821e-06, 8.90426e-08, 8.25375e-10, 0.0, 0.0),
    17: (0.0, -5.80273e-05, 1.02178e-06, -1.20401e-08, 1.3822e-10, -1.4319e-12, 4.6459e-15),
    18: (0.0, -6.267e-05, 5.15668e-07, -2.52254e-09, 6.78134e-11, -1.19011e-12, 4.17696e-15),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (21.1572, 0.8, (1.91082, 35.2)),  # 1
        (9.8328, 5.7551, None),
        (-23.5919, 0.45, (1.587, 59.6)),
        (-1000.0, 0.2, None),
        (29.7168, 1.4436, (1.94595, 18)),  # 5
        (85.1532, d6, None),
        (12.4225, 2.0568, (1.772, 50)),
        (-228.2432, 1.0, None),
        (INF, 2.23, None),  # 9: stop
        (39.7153, 1.2813, (1.8061, 33.3)),  # 10
        (6.9518, 2.5655, (1.497, 81.6)),
        (-30.4707, 1.5, None),
        (47.0449, 1.2469, (1.53172, 48.8)),
        (-153.2864, d14, None),
        (-90.5731, 0.3, (1.81, 41)),  # 15
        (14.2664, d16, None),
        (32.7655, 3.3825, (1.81, 41)),
        (-83.3716, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8743471B2/embodiment-4")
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
