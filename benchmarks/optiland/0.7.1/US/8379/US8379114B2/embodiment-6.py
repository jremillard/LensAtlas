"""US8379114B2/embodiment-6: zoom lens, 13 elements, 4.65 to 70.498 mm, f/3.39 to 6.1. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d23, d25
    1: (4.65, 3.39068, 42.3492, 0.3, 17.6999, 1.4677, 5.5904, 4.297, 0.494366),
    2: (18.5999, 4.71336, None, 11.549, 5.1424, 10.1832, 2.5771, 7.3103, 0.51125),
    3: (70.4984, 6.10116, None, 22.2968, 0.8542, 15.7126, 7.3873, 2.5001, 0.466029),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -1.99668e-04, 8.31248e-06, -1.61821e-07, 9.42854e-10, 0.0),
    8: (0.0, -3.69464e-04, -1.9487e-05, 1.80882e-06, -6.49892e-08, 0.0),
    14: (0.0, -2.42537e-04, -1.73202e-05, 1.99941e-07, -5.74143e-08, 0.0),
    15: (0.0, 3.5331e-04, -2.15028e-05, 6.83562e-07, 0.0, 0.0),
    19: (0.0, 1.76798e-03, 1.01479e-04, -2.20701e-08, 5.30247e-07, 0.0),
    21: (0.0, -3.44609e-06, 3.37595e-06, -1.52317e-08, -1.18245e-09, 0.0),
    22: (0.0, -5.97461e-04, 2.829e-05, -1.54049e-06, 2.96146e-08, -7.59166e-10),
    23: (0.0, -6.67729e-04, 2.20877e-05, -9.57433e-07, -3.56583e-09, 0.0),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (46.7519, 2.6565, (1.497, 81.6)),  # 1
        (-58.7464, 0.01, (1.56732, 42.8)),
        (-58.7464, 0.75, (2.00272, 19.3)),
        (-134.8674, 0.15, None),
        (27.1946, 1.573, (1.6968, 55.5)),  # 5
        (83.0216, d6, None),
        (28.896, 0.3, (1.85135, 40.1)),
        (5.1571, 3.7895, None),
        (-7.9388, 0.3, (1.713, 53.9)),
        (-256.7258, 0.15, None),  # 10
        (27.6294, 1.2145, (1.94595, 18)),
        (-33.2046, d12, None),
        (INF, 0.3, None),  # 13: stop
        (4.908, 3.0747, (1.52501, 70.3)),
        (-13.2456, 0.7879, None),  # 15
        (-17.7887, 1.0934, (1.6968, 55.5)),
        (-6.5943, 0.01, (1.56732, 42.8)),
        (-6.5943, 0.4, (1.684, 31.3)),
        (22.6077, d19, None),
        (63.006, 0.5, (1.684, 31.3)),  # 20
        (15.88, d21, None),
        (11.6645, 1.9196, (1.52501, 70.3)),
        (-68.0018, d23, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8379114B2/embodiment-6")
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
