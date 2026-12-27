"""US8867145B2/embodiment-3: zoom lens, 12 elements, 14.4 to 43.416 mm, f/3.62 to 5.57. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d24
    1: (14.4002, 3.62449, 39.8403, 0.4, 3.4065, 12.3305, 23.484125),
    2: (25.0041, 4.8351, None, 7.3024, 3.1847, 5.6573, 33.569305),
    3: (43.4162, 5.56588, None, 18.718, 4.1065, 1.6, 44.184036),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 1.39196e-05, -8.50233e-08, -2.35288e-09, 0.0),
    19: (0.0, 5.70926e-04, -7.94359e-07, 4.53692e-08, -1.69327e-10),
    20: (0.0, 5.49448e-04, 1.12374e-07, 3.79362e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (37.3226, 1.2, (1.84666, 23.8)),  # 1
        (26.9484, 1.423, None),
        (27.4133, 5.3674, (1.58913, 61.3)),
        (-3741.8066, d4, None),
        (62.2682, 0.7, (1.7725, 49.6)),  # 5
        (9.1927, 5.02, None),
        (-59.9366, 0.7, (1.7725, 49.6)),
        (18.7173, 0.15, None),
        (14.4193, 3.7209, (1.71736, 29.5)),
        (-33.1666, d10, None),  # 10
        (-17.1401, 0.7, (1.52996, 55.8)),
        (-244.9155, d12, None),
        (204.2579, 1.5, (1.713, 53.9)),
        (-53.7327, 1.5, None),
        (INF, 0.5, None),  # 15: stop
        (15.7019, 3.2368, (1.62299, 58.1)),
        (-14.7042, 0.7, (1.8061, 33.3)),
        (435.018, 6.9035, None),
        (-236.8685, 1.3475, (1.52996, 55.8)),
        (-90.5584, 1.6115, None),  # 20
        (17.2604, 3.6107, (1.48749, 70.4)),
        (-13.9354, 0.6596, None),
        (-11.0142, 0.8, (1.7725, 49.6)),
        (-51.0664, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8867145B2/embodiment-3")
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
