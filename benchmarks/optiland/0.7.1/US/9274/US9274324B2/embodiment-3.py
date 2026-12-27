"""US9274324B2/embodiment-3: zoom lens, 13 elements, 5.975 to 23.897 mm, f/1.45 to 2.38. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d2, d8, d18, d20, d25
    1: (5.9746, 1.44511, 37.1393, 0.5, 18.7352, 4.268, 1.0, 3.531826),
    2: (11.9355, 1.73607, None, 5.66, 7.2189, 7.5375, 2.2743, 3.553083),
    3: (23.8973, 2.38255, None, 8.644, 0.15, 17.8758, 2.1005, 3.517294),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.70896e-05, 5.7044e-07, -3.32025e-09, 6.47842e-12),
    4: (0.0, -5.37307e-05, -3.50264e-07, 4.30784e-09, 7.70405e-11),
    9: (0.568103, -7.51511e-05, -5.41161e-07, 3.34753e-09, -6.19723e-11),
    17: (0.0, -1.72215e-04, 1.53568e-07, 9.4905e-09, 0.0),
    18: (0.0, -6.2094e-05, -5.72056e-08, 8.02586e-10, 2.36175e-10),
    21: (0.0, -6.11523e-05, -4.2047e-07, 2.31432e-08, -4.21001e-10),
}  # fmt: skip


def rows(d2, d8, d18, d20, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (18.244, 4.464, (1.62336, 61.9)),  # 1
        (62.81, d2, None),
        (51.583, 0.75, (1.73173, 53.1)),
        (8.318, 5.615, None),
        (-21.05, 1.0, (1.64101, 60.2)),  # 5
        (21.164, 0.15, None),
        (18.331, 1.981, (1.99, 19)),
        (54.051, d8, None),
        (14.11, 1.985, (1.90637, 32)),
        (-2150.469, 1.464, None),  # 10
        (12.361, 1.94, (1.71972, 54.3)),
        (-689.693, 0.5, (1.93464, 19.9)),
        (9.89, 1.873, None),
        (INF, 0.946, None),  # 14: stop
        (163.72, 1.0, (1.93168, 25.6)),  # 15
        (18.119, 0.854, None),
        (13.536, 2.604, (1.70623, 55.2)),
        (-19.555, d18, None),
        (19.754, 1.583, (1.99, 19)),
        (62.396, d20, None),  # 20
        (24.717, 0.75, (1.66426, 30.9)),
        (11.198, 0.15, None),
        (9.247, 1.618, (1.8761, 41.2)),
        (15.444, 0.5, (1.71256, 36.7)),
        (10.554, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9274324B2/embodiment-3")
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
