"""US8014079B2/table-8: zoom lens, 9 elements, 4.653 to 34.893 mm, f/3.39 to 6.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d15, d17, d19
    1: (4.6532, 3.39062, 41.3389, 0.33, 11.025, 3.2861, 4.4198, 0.847507),
    2: (12.7463, 4.90571, None, 6.2145, 4.795, 9.9694, 4.5396, 0.821105),
    3: (34.8928, 6.12988, None, 13.0, 0.89, 15.6596, 3.4926, 0.851895),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 7.11781e-06, 1.29957e-06, -6.71076e-08, 1.83321e-09, -2.64889e-11, 1.58897e-13),
    5: (0.0, -5.41893e-04, -2.74186e-05, 6.68199e-06, -1.14304e-06, 7.39873e-08, -2.04786e-09),
    11: (0.0, -7.23575e-04, 1.26368e-04, -3.8613e-05, 7.68227e-06, 1.54012e-07, -9.57976e-08),
    12: (0.0, 1.78219e-03, 2.08679e-04, -6.97604e-05, 1.8795e-05, -1.02863e-06, -5.57732e-08),
    16: (0.0, 1.30949e-03, -1.04056e-04, 5.71297e-06, -1.30572e-07, 0.0, 0.0),
    17: (0.0, 1.62164e-03, -1.33226e-04, 6.62129e-06, -1.45371e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (15.5745, 0.5, (1.84666, 23.8)),  # 1
        (11.617, 3.12, (1.58332, 59.1)),
        (-123.691, d3, None),
        (-130.315, 0.3, (1.8047, 41)),
        (4.467, 2.52, None),  # 5
        (-15.053, 0.3, (1.816, 46.6)),
        (80.658, 0.17, None),
        (13.14, 0.98, (1.94595, 18)),
        (INF, d9, None),
        (INF, 0.3, None),  # 10: stop
        (4.452, 2.41, (1.51845, 70)),
        (-12.787, 0.15, None),
        (5.787, 0.94, (1.65128, 38.3)),
        (14.226, 0.4, (1.84666, 23.8)),
        (3.655, d15, None),  # 15
        (15.8812, 1.4808, (1.58332, 59.1)),
        (-41.564, d17, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8014079B2/table-8")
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
