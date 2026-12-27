"""US9285573B2/embodiment-7: zoom lens, 14 elements, 4.645 to 43.625 mm, f/3.2 to 5.82. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d21, d23, d25, d27
    1: (4.645, 3.2008, 42.7385, 0.3581, 16.5784, 2.5197, 1.8844, 1.0019, 0.773492),
    2: (14.2412, 4.26732, None, 8.58, 5.563, 3.0714, 5.7064, 1.3715, 0.764239),
    3: (43.625, 5.8151, None, 15.833, 0.3, 13.3706, 2.3404, 0.5523, 0.744426),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, -4.08575e-04, 4.969e-05, -1.89373e-06, 3.10661e-08, -1.98167e-10, 0.0),
    8: (0.0, -6.80426e-04, 2.69976e-05, 3.43955e-06, -3.38451e-07, 1.82942e-08, -4.7176e-10),
    9: (0.0, 3.73019e-06, 1.28953e-05, -1.73323e-06, 1.69941e-07, -6.09688e-09, 7.13836e-11),
    14: (0.0, -3.84337e-05, 9.01694e-05, -2.51217e-05, 5.73805e-06, -4.54685e-07, 9.77076e-09),
    15: (0.0, 1.14168e-03, 7.4196e-05, -2.5013e-06, 8.24987e-07, 2.13081e-07, -2.40496e-08),
    22: (0.0, -9.61949e-05, -1.04964e-05, -3.1795e-07, -1.18593e-08, 0.0, 0.0),
    23: (0.0, -1.3192e-04, -1.02358e-05, -4.94168e-07, 0.0, 0.0, 0.0),
    24: (0.0, -6.75514e-04, 5.77171e-05, -2.48485e-06, 6.06957e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d21, d23, d25, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (35.1323, 0.65, (1.84666, 23.8)),  # 1
        (20.0347, 0.01, (1.56732, 42.8)),
        (20.0347, 2.4518, (1.497, 81.6)),
        (123.4466, 0.15, None),
        (20.3739, 2.0702, (1.8042, 46.5)),  # 5
        (76.9163, d6, None),
        (165.0827, 0.3, (1.8047, 41)),
        (5.3309, 3.6844, None),
        (-10.4789, 0.4, (1.772, 50)),
        (-64.177, 0.15, None),  # 10
        (28.2246, 1.0537, (1.94595, 18)),
        (-39.0071, d12, None),
        (INF, 0.0, None),  # 13: stop
        (5.1623, 2.4113, (1.51845, 70)),
        (-24.9114, 0.7493, None),  # 15
        (7.1514, 2.0905, (1.744, 44.7)),
        (-6.5851, 0.01, (1.56732, 42.8)),
        (-6.5851, 0.3, (1.90366, 31.3)),
        (4.4191, 1.2751, None),
        (12.1563, 0.8822, (1.497, 81.6)),  # 20
        (64.7698, d21, None),
        (19.744, 1.2005, (1.772, 50)),
        (72.0161, d23, None),
        (48.6215, 1.0, (1.48786, 70.3)),
        (-48.6215, d25, None),  # 25
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9285573B2/embodiment-7")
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
