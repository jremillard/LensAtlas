"""US8736972B2/example-3: zoom lens, 11 elements, 2.96 to 6.96 mm, f/3.66 to 5.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d7, d15, d18
    1: (2.96, 3.66, 55.89, 11.63417, 8.47522, 3.0),
    2: (4.91, 4.27, None, 3.98852, 7.95169, 11.16918),
    3: (6.96, 5.05, None, 1.0, 3.6, 18.5094),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.32997e-04, 9.81077e-06, -3.4961e-07, 3.32818e-09),
    2: (0.0, -5.57781e-04, -2.2122e-05, 2.23257e-06, -1.03032e-07),
    7: (0.0, -2.2912e-05, -7.02462e-06, 7.27296e-07, -2.4126e-08),
    9: (0.0, -5.42698e-05, 2.84884e-05, -3.99752e-06, 3.52551e-07),
    10: (0.0, 3.33188e-04, 4.47444e-05, -5.9745e-06, 4.98472e-07),
    19: (0.0, -2.9619e-04, -2.19516e-05, 3.85472e-07, -2.49988e-08),
}  # fmt: skip


def rows(d7, d15, d18):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (4216.1852, 0.6, (1.8513, 40.1)),  # 1
        (5.3683, 2.6413, None),
        (INF, 7.7, (1.804, 46.57)),
        (INF, 1.2, None),
        (-7.0995, 0.5351, (1.883, 40.8)),  # 5
        (18.5486, 1.8998, (1.8048, 24.73)),
        (-9.4688, d7, None),
        (INF, 0.1, None),  # 8: stop
        (7.0238, 2.9989, (1.5891, 61.25)),
        (-21.8747, 1.0, None),  # 10
        (8.893, 1.3893, (1.4969, 81.6)),
        (-8.206, 0.5, (1.834, 37.34)),
        (7.9729, 0.6128, None),
        (-12.6989, 0.7262, (1.7199, 50.34)),
        (-9.5168, d15, None),  # 15
        (15.1315, 2.3811, (1.4969, 81.6)),
        (-11.0, 0.5, (1.6989, 30.05)),
        (-20.7664, d18, None),
        (8.4, 3.0, (1.4874, 70.44)),
        (-9.2, 1.0, (1.9036, 31.31)),  # 20
        (-18.6066, 0.5, None),
        (INF, 0.2, (1.5167, 64.19)),
        (INF, 0.4, None),
        (INF, 0.5, (1.5167, 64.19)),
        (INF, 0.4, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8736972B2/example-3")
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
