"""US9274326B2/embodiment-3: zoom lens, 9 elements, 3.35 to 18.554 mm, f/2.47 to 7.02. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14, d19
    1: (3.3499, 2.47058, 32.84565, 11.9088, 2.354, 1.6, 0.497568),
    2: (7.8785, 3.77635, None, 3.8006, 3.568, 4.5766, 0.524349),
    3: (18.5539, 7.02377, None, 0.5, 4.5, 13.3628, 0.441031),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -3.20238e-03, 2.17658e-04, -6.31363e-06, 6.74808e-08, 0.0, 0.0, 0.0),
    4: (0.0, -2.86474e-03, 2.03332e-04, -3.9735e-06, 4.16378e-09, 0.0, 0.0, 0.0),
    5: (0.0, -3.16879e-04, 6.75792e-05, -6.36942e-06, 4.58581e-07, -3.11896e-08, 1.16039e-09, -1.5698e-11),
    6: (0.0, -6.39966e-04, 1.0304e-04, -7.80486e-06, 1.78116e-07, -1.32873e-10, 0.0, 0.0),
    11: (0.0, -6.83493e-03, -1.67841e-03, -3.0473e-04, -2.98412e-06, 9.47513e-07, 0.0, 0.0),
    12: (0.0, -3.62109e-03, -1.97182e-03, -7.75409e-04, 5.84871e-05, 0.0, 0.0, 0.0),
    13: (0.0, -1.48948e-02, 1.54731e-03, -1.52913e-04, 1.01043e-05, 0.0, 0.0, 0.0),
    14: (0.0, -1.7986e-02, 1.79049e-03, -1.8602e-04, 1.01395e-05, 0.0, 0.0, 0.0),
    15: (0.0, -3.52868e-04, 4.73256e-05, -1.50508e-06, 1.418e-08, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (15.9299, 0.3, (1.883, 40.8)),  # 1
        (6.1609, 3.6652, None),
        (33.5242, 0.3, (1.8047, 41)),
        (6.9991, 0.6341, None),
        (7.8772, 1.2943, (2.102, 16.8)),  # 5
        (12.4792, d6, None),
        (INF, -0.2, None),  # 7: stop
        (3.5674, 2.9059, (1.5168, 64.2)),
        (-6.0816, 0.4, (2.00272, 19.3)),
        (-12.1583, 0.15, None),  # 10
        (2.853, 0.7542, (1.52996, 55.8)),
        (2.3435, d12, None),
        (5.2435, 0.6, (1.52996, 55.8)),
        (3.8394, d14, None),
        (25.9654, 1.4274, (1.75501, 51.2)),  # 15
        (-24.1476, 0.5, (1.497, 81.6)),
        (-50.0, 0.31, None),
        (INF, 0.6, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9274326B2/embodiment-3")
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
