"""US8670185B2/embodiment-5: zoom lens, 27 elements, 30 to 240.01 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 34

POSITIONS = {  # focal length, F-number, half field, d18, d26, d29, d33, d52
    1: (30.0, 2.8, 27.4, 0.69, 95.62, 11.12, 1.8, 45.418351),
    2: (61.04, 2.8, 14.29, 41.94, 37.16, 25.5, 4.63, 45.424335),
    3: (89.49, 2.8, 9.86, 57.63, 13.89, 30.34, 7.36, 45.421603),
    4: (121.39, 2.8, 7.3, 68.51, 3.1, 29.52, 8.1, 45.411409),
    5: (240.01, 2.8, 3.71, 87.53, 17.85, 2.04, 1.8, 45.368895),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (-1.62375, 8.55946e-09, 1.49002e-12, -1.39032e-16, 7.10924e-20, -1.33389e-23),
    19: (79.5373, 1.99377e-07, -6.8668e-10, 1.26008e-13, 1.08551e-16, -1.49475e-18),
}  # fmt: skip


def rows(d18, d26, d29, d33, d52):
    """Surfaces 1 to 52: radius, thickness, (index, Abbe number)."""
    return [
        (-6789.5, 10.5, (1.60311, 60.6)),  # 1
        (-331.597, 15.17, None),
        (-286.734, 3.3, (1.6968, 55.5)),
        (146.943, 1.08, None),
        (130.643, 7.91, (1.80809, 22.8)),  # 5
        (227.276, 14.48, None),
        (-189.724, 3.2, (1.7725, 49.6)),
        (1008.616, 1.1, None),
        (218.041, 17.5, (1.60311, 60.6)),
        (-173.67, 0.2, None),  # 10
        (208.854, 3.1, (1.84666, 23.8)),
        (112.833, 2.07, None),
        (133.357, 14.84, (1.43387, 95.1)),
        (-452.051, 0.2, None),
        (168.804, 9.45, (1.43387, 95.1)),  # 15
        (-3065.086, 0.2, None),
        (99.72, 10.89, (1.497, 81.5)),
        (523.59, d18, None),
        (230.232, 1.5, (1.7725, 49.6)),
        (30.651, 10.77, None),  # 20
        (-48.977, 1.2, (1.618, 63.3)),
        (127.503, 0.15, None),
        (64.327, 9.08, (1.72047, 34.7)),
        (-44.465, 1.33, None),
        (-35.281, 1.2, (1.618, 63.3)),  # 25
        (-183.716, d26, None),
        (-93.624, 1.5, (1.755, 52.3)),
        (575.613, 3.5, (1.92286, 18.9)),
        (-474.068, d29, None),
        (924.013, 5.04, (1.618, 63.3)),  # 30
        (-76.462, 0.2, None),
        (195.717, 3.36, (1.60311, 60.6)),
        (-774.105, d33, None),
        (INF, 2.0, None),  # 34: stop
        (57.778, 7.64, (1.48749, 70.2)),  # 35
        (-90.744, 1.5, (2.00069, 25.5)),
        (122.152, 0.2, None),
        (41.057, 7.04, (1.58913, 61.1)),
        (748.56, 20.54, None),
        (-1351.796, 1.0, (1.883, 40.8)),  # 40
        (53.351, 3.65, (1.92286, 18.9)),
        (-634.824, 9.07, None),
        (-42.932, 1.0, (1.883, 40.8)),
        (46.969, 5.31, None),
        (59.871, 5.89, (1.51633, 64.1)),  # 45
        (-56.336, 0.15, None),
        (93.037, 6.07, (1.48749, 70.2)),
        (-46.166, 5.79, None),
        (72.479, 3.15, (1.48749, 70.2)),
        (131.64, 5.46, None),  # 50
        (-30.964, 1.3, (1.80518, 25.4)),
        (-45.224, d52, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8670185B2/embodiment-5")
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
