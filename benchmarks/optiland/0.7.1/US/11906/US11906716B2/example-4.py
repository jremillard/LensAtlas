"""US11906716B2/example-4: zoom lens, 17 elements, 24.7 to 67.9 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d18, d21, d27, d33
    1: (24.7, 2.92, 42.54, 2.0, 20.342, 10.475, 4.711, 5.973, 11.755537),
    2: (50.0, 2.92, None, 16.966, 6.266, 3.778, 14.758, 2.03, 26.424295),
    3: (67.9, 2.92, None, 30.403, 2.0, 2.048, 17.0, 2.0, 30.20645),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.65692e-06, -1.64542e-09, 3.72186e-13, 4.82369e-15),
    15: (0.0, -3.70657e-06, 3.18672e-09, -1.82835e-11, 3.59863e-14),
    27: (0.0, 1.13375e-05, -1.49475e-08, 6.38011e-11, -1.10074e-13),
    30: (0.0, -5.84233e-06, -2.49185e-08, 2.2668e-11, -7.54165e-14),
}  # fmt: skip


def rows(d5, d13, d18, d21, d27, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (500.0, 2.5, (1.84666, 23.8)),  # 1
        (128.5654, 5.629, (1.7725, 49.62)),
        (1528.3565, 0.2, None),
        (51.0685, 4.893, (1.816, 46.59)),
        (84.5957, d5, None),  # 5
        (150.2756, 2.0, (1.74389, 49.53)),
        (19.5218, 9.332, None),
        (-70.599, 1.3, (1.83481, 42.73)),
        (68.8663, 0.377, None),
        (44.7171, 5.665, (1.78472, 25.64)),  # 10
        (-66.3119, 4.463, None),
        (-25.4625, 1.3, (1.603, 65.44)),
        (-54.4747, d13, None),
        (INF, 1.5, None),  # 14: stop
        (93.5557, 2.758, (1.58913, 61.15)),  # 15
        (731.3943, 0.2, None),
        (45.88, 5.212, (1.59319, 67.9)),
        (-126.9127, d18, None),
        (57.24, 1.3, (1.738, 32.33)),
        (21.3782, 8.742, (1.49782, 82.57)),  # 20
        (-52.7685, d21, None),
        (-23.6692, 1.2, (1.738, 32.33)),
        (-59.4644, 0.2, None),
        (110.3346, 5.8, (1.59349, 67)),
        (-32.1046, 4.444, None),  # 25
        (-114.5585, 3.326, (1.74389, 49.53)),
        (-41.8456, d27, None),
        (-51.0521, 2.929, (1.94594, 17.98)),
        (-33.3238, 0.2, None),
        (-98.8101, 1.5, (1.85108, 40.12)),  # 30
        (58.4711, 6.329, None),
        (-25.4692, 1.4, (1.6968, 55.52)),
        (-42.7921, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11906716B2/example-4")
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
