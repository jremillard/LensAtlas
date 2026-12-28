"""US8331033B2/embodiment-4: zoom lens, 6 elements, 3.754 to 10.699 mm, f/3.2 to 5.2. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d2, d4, d11
    1: (3.754, 3.2, 41.23755, 2.66967, 4.3591, 1.37792),
    2: (6.0206, 4.416, 25.53605, 0.7, 4.10576, 3.60092),
    3: (10.6988, 5.2, 14.73425, 0.78255, 0.87677, 6.74737),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (5.0, 3.4975e-05, -2.3811e-05, 8.2658e-07),
    2: (-2.6439, 2.7465e-03, -9.1294e-05, 9.0311e-07),
    3: (-5.0, 3.4545e-03, -8.4642e-04, 1.4317e-04),
    4: (-3.4334, -8.7302e-04, -5.1292e-04, 1.6361e-04),
    6: (-0.9847, 7.0798e-03, 1.1301e-03, 5.578e-04),
    7: (-3.3601, 3.3391e-02, -6.8196e-03, 3.6382e-04),
    8: (-5.0, 5.5362e-02, -1.3383e-02, -1.7622e-03),
    9: (-1.5074, 5.5295e-02, 1.2251e-02, -4.2562e-03),
    10: (-1.2769, -4.2206e-03, 9.8202e-03, -1.2616e-03),
    11: (-2.5874, 1.7247e-02, -6.5249e-03, 1.7292e-03),
    12: (-4.9984, -3.3826e-03, 8.6972e-04, -2.0514e-05),
    13: (4.6501, -2.9346e-03, 5.7926e-04, 2.9937e-05),
}  # fmt: skip


def rows(d2, d4, d11):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (-39.6101, 0.55, (1.7432, 49.34)),  # 1
        (4.5728, d2, None),
        (4.9091, 0.7619, (1.6298, 19.2)),
        (10.0889, d4, None),
        (INF, 0.0, None),  # 5: stop
        (2.1873, 1.1902, (1.53071, 55.67)),
        (-3.7832, 0.2, None),
        (-11.1657, 0.5, (1.63493, 23.89)),
        (2.6071, 0.2, None),
        (2.1724, 0.8988, (1.53071, 55.67)),  # 10
        (1.9094, d11, None),
        (26.1549, 1.6156, (1.6298, 19.2)),
        (-10.6782, 0.8768, None),
        (INF, 0.4, (1.51633, 64.14)),
        (INF, 0.4, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8331033B2/embodiment-4")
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
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
