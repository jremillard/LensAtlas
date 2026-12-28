"""US9897788B2/example-3: zoom lens, 11 elements, 11.33 mm, f/4.1 to 3.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d2, d6, d15, d17, d20
    1: (11.33, 4.1, 50.33, 13.0, 21.99, 1.3, 8.13, 9.0),
    2: (16.0, 4.81, 40.49, 13.0, 11.32, 1.49, 5.89, 16.86),
    3: (21.4, 5.72, 32.55, 13.0, 5.23, 1.64, 6.21, 22.96),
    4: (11.33, 3.97, 50.34, 11.28, 21.99, 1.3, 2.42, 14.71),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.00391e-05, -2.60052e-08, -3.69546e-11, 1.1026e-13),
    2: (-0.512028, 3.33543e-05, 1.0997e-07, 6.82204e-10, -2.76427e-12),
    15: (0.0, 2.18797e-04, 2.23195e-06, -3.26024e-08, 1.10549e-09),
}  # fmt: skip


def rows(d2, d6, d15, d17, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (34.602, 2.0, (1.76385, 48.5)),  # 1
        (11.887, d2, None),
        (-55.975, 1.0, (1.72916, 54.7)),
        (17.825, 3.37, None),
        (28.168, 4.51, (1.90366, 31.3)),  # 5
        (INF, d6, None),
        (INF, 0.4, None),  # 7: stop
        (11.67, 4.65, (1.42407, 66.1)),
        (-11.71, 1.0, (1.6968, 55.5)),
        (-901.269, 0.2, None),  # 10
        (13.311, 3.92, (1.497, 81.5)),
        (-20.012, 0.81, None),
        (50.39, 3.51, (1.59522, 67.7)),
        (-10.957, 0.8, (1.85135, 40.1)),
        (-37.485, d15, None),  # 15
        (-25.311, 0.8, (1.83481, 42.7)),
        (24.653, d17, None),
        (-70.258, 7.06, (1.53172, 48.8)),
        (-9.943, 1.1, (1.883, 40.8)),
        (-18.019, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9897788B2/example-3")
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
