"""US8711489B2/example-1-5: zoom lens, 11 elements, 12.242 to 48.982 mm, f/3.57 to 6.43. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d9, d16, d18, d20
    1: (12.242, 3.57, 44.865, 5.4462, 30.9699, 2.0, 9.9696, 12.5),
    2: (24.478, 4.79, None, 7.265, 13.586, 5.5238, 23.3058, 11.2051),
    3: (48.982, 6.43, None, 5.6269, 1.4422, 17.4737, 25.8429, 10.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (32.2556, 4.0016e-05, -3.4885e-07, 5.8864e-10, 2.4294e-12, -8.0532e-15),
    4: (-0.7597, 3.5415e-05, -2.7107e-07, -2.8882e-09, 2.739e-11, -6.8676e-14),
    10: (-0.4685, -7.0899e-06, 7.3547e-08, 3.4418e-10, 4.2625e-12, 0.0),
    11: (-1.1167, 4.1136e-05, 3.8178e-09, -1.2688e-10, 8.8706e-12, 0.0),
    17: (553.4829, 2.1089e-04, -1.5222e-05, 8.5645e-07, -2.6209e-08, 3.0811e-10),
    18: (4.8168, 1.6472e-04, -1.6077e-05, 8.1995e-07, -2.3975e-08, 2.6635e-10),
}  # fmt: skip


def rows(d6, d9, d16, d18, d20):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (28.8842, 1.5, (1.7725, 49.6)),  # 1
        (15.5188, 8.0, None),
        (100.0, 1.5, (1.58313, 59.38)),
        (14.4535, 4.34, None),
        (23.7733, 4.5, (1.84666, 23.78)),  # 5
        (188.0989, d6, None),
        (-30.9233, 0.8, (1.83481, 42.71)),
        (233.918, 1.5, (1.84666, 23.78)),
        (-310.2906, d9, None),
        (15.7662, 3.57, (1.6935, 53.21)),  # 10
        (-49.3865, 1.5, None),
        (INF, 1.0, None),  # 12: stop
        (42.8599, 2.58, (1.48749, 70.23)),
        (424.6663, 0.8, (1.90366, 31.32)),
        (10.4753, 3.9, (1.48749, 70.23)),  # 15
        (-20.1406, d16, None),
        (-262.4056, 0.8, (1.6935, 53.21)),
        (20.4782, d18, None),
        (-125.3414, 3.0, (1.92286, 18.9)),
        (-34.444, d20, None),  # 20
        (INF, 4.08, (1.51633, 64.14)),
        (INF, 0.745, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8711489B2/example-1-5")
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
