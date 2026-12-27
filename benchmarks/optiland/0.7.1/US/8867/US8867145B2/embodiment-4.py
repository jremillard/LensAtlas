"""US8867145B2/embodiment-4: zoom lens, 12 elements, 14.399 to 43.414 mm, f/3.61 to 5.52. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d24
    1: (14.3994, 3.61279, 39.8262, 0.4, 3.47, 11.9146, 22.772075),
    2: (25.0028, 4.82536, None, 6.9522, 3.2891, 5.5087, 32.983298),
    3: (43.4142, 5.52388, None, 18.4058, 4.17, 1.6, 43.358252),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.13941e-05, 1.5334e-07, -2.82359e-10, 0.0),
    19: (0.0, 4.63655e-04, -1.84239e-07, 5.83649e-08, -3.63492e-10),
    20: (0.0, 4.46471e-04, 8.56266e-07, 5.42542e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (34.5886, 1.2, (1.84666, 23.8)),  # 1
        (24.7302, 1.6827, None),
        (24.9068, 5.6052, (1.58913, 61.3)),
        (647.4525, d4, None),
        (38.7823, 0.7, (1.7725, 49.6)),  # 5
        (8.5964, 5.02, None),
        (-70.8856, 0.7, (1.7725, 49.6)),
        (20.1781, 0.15, None),
        (14.5251, 2.9205, (1.84666, 23.8)),
        (-363.3293, d10, None),  # 10
        (-24.3507, 0.7, (1.8061, 40.7)),
        (-108.6299, d12, None),
        (111.7059, 1.5, (1.52996, 55.8)),
        (-60.4786, 1.5, None),
        (INF, 0.5, None),  # 15: stop
        (17.8127, 3.2181, (1.62041, 60.3)),
        (-12.7174, 0.7, (1.8061, 33.3)),
        (-103.5257, 6.483, None),
        (97.5207, 1.906, (1.52996, 55.8)),
        (-130.5585, 2.9087, None),  # 20
        (16.8141, 3.2985, (1.48749, 70.4)),
        (-21.3863, 0.9136, None),
        (-13.4282, 0.8, (1.7725, 49.6)),
        (-77.4117, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8867145B2/embodiment-4")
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
