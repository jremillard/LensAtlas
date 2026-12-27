"""US8325425B2/table-21: zoom lens, 8 elements, 7 to 46.108 mm, f/3.43 to 5.97. Optiland 0.7.1.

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
    1: (7.0002, 3.42534, 31.0628, 0.6, 16.6466, 2.3747, 6.2903, 0.507677),
    2: (17.9935, 4.28755, None, 6.5818, 2.8215, 3.4807, 9.7403, 0.547387),
    3: (46.1078, 5.96646, None, 17.3687, 1.0, 17.1718, 1.5619, 0.501603),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 4.56239e-05, -6.94009e-07, 1.8122e-08, -8.02787e-11),
    5: (-1.98341, 1.07747e-03, -7.31374e-06, 1.86112e-07, 5.59108e-10),
    9: (-0.353088, 4.87967e-05, 2.95696e-05, -7.13705e-06, 7.21043e-07),
    14: (0.0, 6.02721e-05, 2.35414e-06, -1.45477e-07, 3.81222e-09),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (21.67895, 0.8, (2.0017, 20.6)),  # 1
        (16.21267, 3.2, (1.72916, 54.7)),
        (174.7444, d3, None),
        (-53.85976, 1.1, (1.85976, 40.6)),
        (5.71997, 0.9263, None),  # 5
        (7.76084, 1.7, (2.0017, 20.6)),
        (16.00169, d7, None),
        (INF, 0.0, None),  # 8: stop
        (4.2808, 2.5, (1.85135, 40.1)),
        (7.80657, 0.4, (2.0017, 20.6)),  # 10
        (3.57214, 0.5, None),
        (9.44005, 1.5, (1.7725, 49.6)),
        (214.2213, d13, None),
        (12.42141, 1.8, (1.62299, 58.1)),
        (-75.23346, d15, None),  # 15
        (INF, 1.0, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8325425B2/table-21")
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
