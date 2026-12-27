"""US8325424B2/table-5: zoom lens, 8 elements, 4.574 to 21.984 mm, f/3.18 to 5.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (4.5741, 3.17859, 42.9885, 0.5, 14.2364, 2.0453, 4.9347, 0.50353),
    2: (9.4586, 3.86582, None, 6.5541, 6.0247, 5.1834, 5.1654, 0.479864),
    3: (21.984, 5.42033, None, 13.4853, 1.45, 13.2422, 2.5429, 0.485136),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.11021e-05, 5.76903e-08, -1.20097e-09, 7.11123e-12),
    4: (0.0, 2.30985e-04, -2.75552e-06, 1.66601e-08, -7.35706e-11),
    5: (-3.84341, 2.62504e-03, -6.59135e-05, 2.01477e-06, -2.9063e-08),
    9: (-0.334609, -2.42708e-04, -1.34729e-05, 2.29294e-06, 2.49143e-07),
    14: (0.0, -7.38521e-05, 2.41783e-05, -1.21687e-06, 2.41573e-08),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (42.20045, 0.8, (1.84666, 23.8)),  # 1
        (24.97099, 2.9, (1.72916, 54.7)),
        (-75.266, d3, None),
        (-30.93809, 0.9, (1.85976, 40.6)),
        (5.39301, 1.4891, None),  # 5
        (7.94718, 1.7, (1.94595, 18)),
        (16.31084, d7, None),
        (INF, 0.0, None),  # 8: stop
        (4.79974, 2.5, (1.85976, 40.6)),
        (-14.66516, 0.4, (1.84666, 23.8)),  # 10
        (4.21186, 0.6, None),
        (35.77043, 1.7, (1.883, 40.8)),
        (-12.04398, d13, None),
        (217.1811, 1.8, (1.58913, 61.3)),
        (-13.09408, d15, None),  # 15
        (INF, 1.0, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8325424B2/table-5")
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
