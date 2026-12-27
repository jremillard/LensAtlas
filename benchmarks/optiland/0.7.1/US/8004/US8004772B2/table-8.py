"""US8004772B2/table-8: zoom lens, 8 elements, 4.579 to 21.727 mm, f/2.91 to 6.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d19
    1: (4.5794, 2.9105, 43.523, 13.7226, 2.4384, 3.776, 0.415582),
    2: (10.3078, 4.77133, None, 4.3, 9.4758, 3.2235, 0.375412),
    3: (21.7266, 6.1331, None, 0.2, 21.9238, 2.6013, 0.37756),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -5.16032e-06, 1.36006e-06, -2.35032e-08, 9.64467e-12, 0.0, 0.0),
    2: (-1.36045, 9.62829e-04, 9.75296e-06, -3.60697e-06, 2.88964e-07, -9.50399e-09, 1.08374e-10),
    3: (0.0, 1.46718e-04, 9.99932e-06, -2.39751e-06, 1.71641e-07, -5.32077e-09, 5.98708e-11),
    5: (0.0, -6.52447e-04, -7.02093e-06, -1.00791e-05, 2.75597e-06, -3.51282e-07, 1.65967e-08),
    14: (0.0, 3.98783e-04, -4.87903e-05, 2.32347e-06, 4.49831e-08, -3.64603e-09, 0.0),
    15: (0.0, 6.34167e-04, -6.11751e-05, 3.80911e-06, -3.34184e-08, -2.00676e-09, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (277.611, 1.06, (1.8047, 41)),  # 1
        (5.186, 1.732, None),
        (9.15, 1.98, (1.99537, 20.7)),
        (17.36, d4, None),
        (5.004, 1.55, (1.80434, 40.8)),  # 5
        (117.925, 0.15, None),
        (12.837, 1.05, (1.72916, 54.7)),
        (-16.641, 0.01, (1.56732, 42.8)),
        (-16.641, 0.4, (1.76182, 26.6)),
        (3.748, 0.583, None),  # 10
        (19.275, 1.03, (1.6968, 55.5)),
        (-23.387, 0.4, None),
        (INF, d13, None),  # 13: stop
        (-116.084, 1.407, (1.68863, 52.8)),
        (-12.268, d15, None),  # 15
        (INF, 0.28, (1.5168, 64.2)),
        (INF, 0.5, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004772B2/table-8")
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
