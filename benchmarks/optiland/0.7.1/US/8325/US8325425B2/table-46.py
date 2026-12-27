"""US8325425B2/table-46: zoom lens, 8 elements, 6.798 to 44.462 mm, f/3.39 to 5.95. Optiland 0.7.1.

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
    1: (6.798, 3.39347, 31.8253, 0.6, 16.5617, 2.2867, 6.1665, 0.489415),
    2: (14.4234, 4.04095, None, 6.5818, 6.2213, 4.3897, 7.8084, 0.495587),
    3: (44.4619, 5.95026, None, 17.0242, 1.0, 17.0896, 1.5064, 0.499613),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.54676e-04, -4.85701e-06, 9.08996e-08, -5.94484e-10),
    5: (-3.54307, 1.75093e-03, -3.51461e-05, 7.02807e-07, -2.8524e-09),
    9: (-0.449859, 1.95364e-04, 3.06104e-05, -5.88023e-06, 6.62772e-07),
    14: (0.0, -2.47044e-05, 1.82158e-05, -1.04997e-06, 2.22666e-08),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (22.52601, 0.8, (1.92286, 20.9)),  # 1
        (16.32565, 3.2, (1.72916, 54.7)),
        (207.7315, d3, None),
        (-58.8845, 1.1, (1.85976, 40.6)),
        (6.29064, 1.2774, None),  # 5
        (8.20213, 1.7, (1.94595, 18)),
        (14.57504, d7, None),
        (INF, 0.0, None),  # 8: stop
        (4.28717, 2.5, (1.85135, 40.1)),
        (8.64793, 0.4, (1.92286, 20.9)),  # 10
        (3.51077, 0.5, None),
        (9.89324, 1.5, (1.7725, 49.6)),
        (270.2438, d13, None),
        (11.85559, 1.8, (1.62299, 58.1)),
        (-149.1825, d15, None),  # 15
        (INF, 1.0, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8325425B2/table-46")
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
