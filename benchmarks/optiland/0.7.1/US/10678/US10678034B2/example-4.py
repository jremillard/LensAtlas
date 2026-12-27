"""US10678034B2/example-4: zoom lens, 18 elements, 16.4 to 34 mm, f/2.85 to 2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d21, d24, d32
    1: (16.4, 2.85, 53.9, 24.176, 3.0, 2.035, 16.0, 26.615),
    2: (24.5, 2.88, None, 10.171, 14.001, 4.457, 8.528, 31.66),
    3: (34.0, 2.87, None, 2.298, 23.546, 2.0, 1.2, 41.455),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.55253e-06, -2.06216e-09, -3.73822e-12, 6.17187e-15),
    2: (-1.0, 8.20822e-06, -1.9455e-09, 8.73648e-11, -2.71723e-13),
    3: (0.0, -2.79582e-06, -3.37193e-09, 4.749e-11, -1.88234e-13),
    24: (0.0, -1.52089e-06, 2.03534e-09, 7.28188e-12, -3.57628e-14),
    32: (0.0, 1.34254e-05, 8.78505e-09, -2.82571e-12, 6.66429e-14),
}  # fmt: skip


def rows(d8, d16, d21, d24, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (193.25434, 3.0, (1.7669, 46.9)),  # 1
        (17.13465, 12.086, None),
        (-200.0, 1.7, (1.7669, 46.9)),
        (99.36571, 1.934, None),
        (-702.67887, 1.7, (1.497, 81.7)),  # 5
        (45.42128, 1.2, None),
        (45.47188, 6.037, (1.7552, 27.6)),
        (-335.54839, d8, None),
        (52.73871, 6.048, (1.64769, 33.7)),
        (-167.28882, 0.1, None),  # 10
        (55.01437, 1.0, (1.84666, 23.8)),
        (20.79608, 4.835, (1.60342, 38)),
        (68.48478, 5.77, None),
        (48.68485, 6.332, (1.497, 81.7)),
        (-36.34788, 1.4, (1.84666, 23.8)),  # 15
        (-49.89711, d16, None),
        (INF, 3.263, None),  # 17: stop
        (-37.12733, 1.3, (1.90366, 31.3)),
        (-213.84119, 0.1, None),
        (-3697.4139, 2.901, (1.84666, 23.8)),  # 20
        (-52.57832, d21, None),
        (-113.43754, 1.3, (1.804, 46.6)),
        (27.30005, 3.766, (1.80518, 25.4)),
        (90.97626, d24, None),
        (32.8237, 7.685, (1.497, 81.7)),  # 25
        (-46.49495, 0.1, None),
        (47.76928, 8.611, (1.497, 81.7)),
        (-28.0, 1.5, (1.7495, 35.2)),
        (179.04198, 0.5, None),
        (80.91519, 5.824, (1.497, 81.7)),  # 30
        (-60.0, 2.0, (1.8061, 41)),
        (728.12773, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10678034B2/example-4")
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
