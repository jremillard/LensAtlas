"""US8325424B2/table-2: zoom lens, 8 elements, 4.581 to 22 mm, f/3.34 to 6.23. Optiland 0.7.1.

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
    1: (4.5807, 3.33997, 42.9736, 0.5, 15.4856, 1.886, 5.0667, 0.519088),
    2: (9.4609, 4.26195, None, 7.9401, 7.7577, 6.9437, 3.8205, 0.463652),
    3: (21.9997, 6.23446, None, 13.0837, 1.45, 15.4487, 2.5245, 0.499921),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 9.54547e-05, -6.85975e-07, 0.0, 0.0),
    5: (-3.14137, 2.36281e-03, -5.94676e-05, 1.73729e-06, -2.29781e-08),
    9: (-0.274176, -2.89782e-04, -1.87247e-05, 1.84381e-06, 2.49143e-07),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (34.84177, 0.8, (1.84666, 23.8)),  # 1
        (22.99333, 3.2, (1.72916, 54.7)),
        (-7811.049, d3, None),
        (-58.44512, 1.2, (1.85976, 40.6)),
        (5.19121, 1.6794, None),  # 5
        (8.20411, 1.7, (1.94595, 18)),
        (16.4195, d7, None),
        (INF, 0.0, None),  # 8: stop
        (4.44243, 2.5, (1.77377, 47.2)),
        (793.4287, 0.4, (1.80518, 25.5)),  # 10
        (4.01346, 0.5, None),
        (15.48439, 1.8, (1.72916, 54.7)),
        (-12.85234, d13, None),
        (121.928, 1.8, (1.58913, 61.3)),
        (-16.82223, d15, None),  # 15
        (INF, 1.0, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8325424B2/table-2")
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
