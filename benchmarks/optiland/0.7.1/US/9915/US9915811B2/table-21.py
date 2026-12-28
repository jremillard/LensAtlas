"""US9915811B2/table-21: zoom lens, 17 elements, 28.7 to 43.88 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d9, d17, d24, d32
    1: (28.7, 4.6, 45.3, 24.743, 5.032, 23.954, 66.070151),
    2: (35.0, 4.6, 38.9, 14.965, 9.756, 15.895, 74.130475),
    3: (43.88, 4.6, 32.3, 7.088, 16.65, 5.93, 84.095257),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.965e-06, -1.833e-10, 9.625e-13, -2.739e-15),
    29: (0.0, -3.186e-06, 1.201e-09, -2.848e-12, 3.902e-14),
}  # fmt: skip


def rows(d9, d17, d24, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (69.64, 2.05, (1.7725, 49.6)),  # 1
        (27.201, 0.2, (1.52972, 42.7)),
        (23.035, 9.7, None),
        (66.845, 1.95, (1.72916, 54.7)),
        (32.191, 8.67, None),  # 5
        (-87.917, 2.33, (1.618, 63.4)),
        (46.539, 5.24, None),
        (53.814, 8.95, (1.6134, 44.3)),
        (-122.685, d9, None),
        (56.394, 3.48, (1.58144, 40.7)),  # 10
        (177.94, 2.36, None),
        (140.867, 1.5, (1.8, 29.9)),
        (28.694, 6.66, (1.59551, 39.2)),
        (-173.644, 6.545, None),
        (72.548, 3.82, (1.497, 81.6)),  # 15
        (-116.078, 1.57, None),
        (INF, d17, None),  # 17: stop
        (-84.818, 1.5, (1.816, 46.6)),
        (35.711, 4.6, (1.65412, 39.7)),
        (-67.461, 0.96, None),  # 20
        (-159.881, 1.5, (1.834, 37.2)),
        (71.757, 0.94, None),
        (66.173, 2.36, (1.80518, 25.4)),
        (387.509, d24, None),
        (34.203, 5.6, (1.8061, 40.9)),  # 25
        (INF, 1.53, (1.83481, 42.7)),
        (22.017, 11.65, (1.497, 81.6)),
        (-55.216, 1.21, None),
        (-3234.831, 0.3, (1.52972, 42.7)),
        (-3234.831, 2.55, (1.834, 37.2)),  # 30
        (34.948, 7.35, (1.48749, 70.2)),
        (-100.886, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9915811B2/table-21")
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
