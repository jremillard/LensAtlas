"""US8902510B2/table-13: zoom lens, 9 elements, 5.14 to 14.81 mm, f/2.8 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d9, d17, d21
    1: (5.14, 2.8, 46.2, 22.064, 9.004, 0.531032),
    2: (10.01, 3.7, 25.4, 6.37, 14.52, 0.531889),
    3: (14.81, 4.5, 17.5, 1.0, 19.959, 0.532919),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -7.761e-05, -1.597e-07, -5.268e-09),
    11: (0.0, -8.177e-05, -1.17e-06, 0.0),
    12: (0.0, 3.629e-04, -7.95e-06, 2.269e-07),
    16: (0.0, 6.701e-04, -2.037e-05, 0.0),
    17: (0.0, 7.333e-04, 2.848e-06, 0.0),
}  # fmt: skip


def rows(d9, d17, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (31.88, 1.637, (1.6968, 55.5)),  # 1
        (13.612, 0.167, (1.52972, 42.7)),
        (11.743, 1.0, None),
        (15.951, 1.2, (1.7725, 49.6)),
        (8.904, 3.415, None),  # 5
        (173.586, 1.2, (1.77251, 49.6)),
        (15.444, 4.416, None),
        (20.405, 2.245, (1.84666, 23.8)),
        (56.532, d9, None),
        (INF, 1.0, None),  # 10: stop
        (7.694, 5.814, (1.49833, 76.1)),
        (-33.767, 0.303, None),
        (11.864, 2.725, (1.497, 81.6)),
        (-13.66, 1.0, (1.834, 37.3)),
        (9.319, 0.438, None),  # 15
        (17.172, 2.288, (1.55332, 71.7)),
        (-24.667, d17, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 0.62, None),
        (INF, 0.5, (1.51633, 64.1)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8902510B2/table-13")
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
