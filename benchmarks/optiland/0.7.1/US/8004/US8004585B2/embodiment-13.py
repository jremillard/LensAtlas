"""US8004585B2/embodiment-13: zoom lens, 19 elements, 12.36 to 58.016 mm, f/3.49 to 5.79. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d23, d31
    1: (12.3601, 3.49386, 44.7403, 0.4209, 13.7989, 3.2098, 4.4073, 15.019756),
    2: (26.7744, 4.94748, None, 12.9271, 5.6781, 3.4219, 1.6013, 26.334618),
    3: (58.0164, 5.78661, None, 26.4526, 1.3151, 4.0175, 0.51, 38.543716),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.776662, 3.17829e-05, -8.33555e-08, -1.21719e-09, 1.59898e-10, -2.0985e-12),
    15: (0.0, -6.992e-06, 1.81625e-06, -2.31634e-08, 1.64207e-09, 0.0),
    16: (0.0, 2.92032e-05, 1.26564e-06, -1.1599e-08, 1.65715e-09, 0.0),
    24: (-0.769668, -3.70313e-05, 8.2704e-07, -5.36566e-08, 1.55393e-09, -9.43912e-12),
    25: (1.15274, 1.22175e-04, 3.94692e-06, -9.69229e-08, 1.8358e-09, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d23, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (79.8574, 1.2, (1.84666, 23.8)),  # 1
        (42.9019, 0.01, (1.56732, 42.8)),
        (42.9019, 4.021, (1.62299, 58.1)),
        (178.4799, 0.15, None),
        (36.4763, 4.214, (1.58913, 61.3)),  # 5
        (156.4886, d6, None),
        (75.4243, 0.7, (1.883, 40.8)),
        (8.6311, 4.992, None),
        (-27.7858, 0.6, (1.72916, 54.7)),
        (22.1691, 0.01, (1.56732, 42.8)),  # 10
        (22.1691, 1.3212, (1.94595, 18)),
        (64.4731, 0.15, None),
        (25.2089, 1.7838, (1.684, 31.3)),
        (200.1363, d14, None),
        (31.5671, 1.9205, (1.68863, 52.8)),  # 15
        (-24.982, d16, None),
        (INF, 0.8, None),  # 17: stop
        (8.8632, 3.8886, (1.51214, 67.9)),
        (-34.5972, 0.01, (1.56732, 42.8)),
        (-34.5972, 0.6, (1.834, 37.3)),  # 20
        (10.4597, 1.0234, None),
        (-171.2923, 0.7, (1.81427, 37.6)),
        (85.4042, d23, None),
        (25.8553, 3.5093, (1.6082, 57.8)),
        (-12.1747, 0.1516, None),  # 25
        (-37.4105, 2.112, (1.48746, 70.3)),
        (-12.1224, 0.01, (1.56732, 42.8)),
        (-12.1224, 0.7, (1.82087, 33.5)),
        (-623.6647, 4.142, None),
        (59.9236, 1.6266, (1.84679, 23.9)),  # 30
        (-573.6451, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004585B2/embodiment-13")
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
