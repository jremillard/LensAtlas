"""US8085475B2/example-1: zoom lens, 16 elements, 7.201 to 13.623 mm, f/4 to 4.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d10, d14, d24, d26, d29
    1: (7.2006, 4.00268, 59.0156, 19.2075, 1.9913, 2.5261, 5.1612, 15.382795),
    2: (9.9053, 3.8538, None, 9.1749, 2.0522, 2.01, 10.965, 15.388074),
    3: (13.6229, 4.09472, None, 1.9157, 1.299, 1.85, 18.0524, 15.398247),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-0.401413, -2.82803e-05, -1.13654e-07, -7.54243e-10, 5.36525e-12, -3.87978e-14),
    29: (0.0, 5.16711e-05, 2.64198e-07, -6.34113e-09, 9.00687e-11, -4.31222e-13),
}  # fmt: skip


def rows(d10, d14, d24, d26, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (32.6161, 2.0, (1.8042, 46.5)),  # 1
        (20.0318, 6.2589, None),
        (28.6219, 1.8, (1.8042, 46.5)),
        (16.57, 2.6412, None),
        (20.5213, 1.7, (1.808, 40.9)),  # 5
        (11.4706, 7.7813, None),
        (-302.2546, 1.05, (1.497, 81.6)),
        (17.8882, 0.26, None),
        (18.0947, 4.0084, (1.8061, 33.3)),
        (60.7962, d10, None),  # 10
        (19.248, 0.7, (1.7433, 49.2)),
        (6.7714, 2.2491, (1.6727, 32.2)),
        (170.5112, 1.8914, None),
        (INF, d14, None),  # 14: stop
        (3979.6595, 0.7, (1.84666, 23.8)),  # 15
        (13.7826, 2.3395, (1.5168, 64.2)),
        (-21.5482, 1.319, None),
        (-9.5357, 0.8, (1.5168, 64.2)),
        (21.1996, 2.8915, (1.497, 81.6)),
        (-15.0247, 0.2, None),  # 20
        (-58.8651, 1.9718, (1.497, 81.6)),
        (-20.7231, 0.2, None),
        (41.6674, 3.2343, (1.497, 81.6)),
        (-20.805, d24, None),
        (26.6563, 0.8, (1.51823, 59)),  # 25
        (17.5364, d26, None),
        (84.0809, 0.9, (1.80518, 25.5)),
        (27.4443, 3.5772, (1.523, 70.1)),
        (-39.9934, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8085475B2/example-1")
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
