"""US12461350B2/example-8: zoom lens, 16 elements, 18.453 to 102.585 mm, f/3.65 to 5.68. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d24, d29
    1: (18.453, 3.649, 40.0795, 1.925, 24.941, 2.033, 10.413, 38.265731),
    2: (35.174, 4.387, None, 16.252, 13.455, 4.953, 7.494, 48.473858),
    3: (102.585, 5.676, None, 41.483, 3.243, 8.771, 3.675, 64.108873),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (81.273, 4.41e-06, -3.56e-08, 1.04e-10, -2.46e-13),
}  # fmt: skip


def rows(d5, d14, d20, d24, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (123.0748, 1.8, (1.80518, 25.43)),  # 1
        (58.263, 6.65, (1.60311, 60.68)),
        (1138.2722, 0.1, None),
        (59.8952, 4.4, (1.66106, 56.09)),
        (263.2417, d5, None),  # 5
        (161.2961, 0.2, (1.55389, 38.09)),
        (135.3684, 1.2, (1.8061, 40.94)),
        (14.0958, 6.05, None),
        (-74.9323, 1.0, (1.8061, 40.94)),
        (28.3988, 0.85, None),  # 10
        (23.8014, 5.5, (1.84666, 23.78)),
        (-38.653, 0.2, None),
        (-33.8807, 1.0, (1.8061, 40.94)),
        (94.5735, d14, None),
        (INF, 0.4, None),  # 15: stop
        (31.0087, 1.2, (1.7552, 27.51)),
        (15.8999, 4.4, (1.49782, 82.56)),
        (-53.0423, 0.1, None),
        (28.4992, 2.5, (1.618, 63.38)),
        (-146.771, d20, None),  # 20
        (-57.7504, 0.8, (1.72916, 54.66)),
        (13.04, 2.4, (1.85026, 32.35)),
        (35.6734, 3.4, None),
        (INF, d24, None),
        (-262.4339, 3.5, (1.5168, 64.12)),  # 25
        (-22.7054, 0.4, None),
        (51.9563, 6.7, (1.48749, 70.45)),
        (-16.7199, 1.2, (1.85026, 32.35)),
        (-68.5435, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12461350B2/example-8")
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
