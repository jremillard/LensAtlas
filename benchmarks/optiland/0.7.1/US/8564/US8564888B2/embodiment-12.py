"""US8564888B2/embodiment-12: zoom lens, 6 elements, 4.574 to 12.879 mm, f/3.23 to 5.12. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6

POSITIONS = {  # focal length, F-number, half field, d2, d8, d10
    1: (4.574, 3.228, 35.356, 4.476, 0.611, 1.439),
    2: (7.639, 3.726, None, 2.312, 0.65, 3.564),
    3: (12.879, 5.123, None, 0.201, 1.363, 4.963),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-28.194, -9.53942e-03, 1.14164e-03, -5.01129e-05, 0.0),
    2: (-0.224, -9.75476e-03, 1.35826e-03, -4.78131e-05, 0.0),
    3: (0.624, -1.58057e-03, -1.23052e-04, 7.62687e-06, 0.0),
    5: (44.632, 5.76135e-04, 1.268e-03, -7.09871e-05, 0.0),
    7: (-1.283, -2.54498e-02, -2.93083e-03, -1.21006e-03, 0.0),
    8: (44.767, -2.16942e-02, -2.05558e-03, -1.25759e-05, 0.0),
    9: (-560206.977, 0.0, 0.0, 0.0, 0.0),
    10: (-0.582, 7.46329e-03, 1.55863e-03, -8.04564e-04, 0.0),
    11: (-4.214, 0.0, 0.0, 0.0, 0.0),
    12: (-0.006, 4.15e-03, -2.49039e-05, -2.17406e-05, 2.21954e-06),
}  # fmt: skip


def rows(d2, d8, d10):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (-20.6604, 0.6681, (1.6935, 53.21)),  # 1
        (6.2554, d2, None),
        (2.8735, 1.2776, (1.77377, 47.17)),
        (-41.3684, 0.518, (1.79491, 25.63)),
        (10.6571, 0.5, None),  # 5
        (INF, 0.1965, None),  # 6: stop
        (7.5874, 0.8263, (1.76802, 49.24)),
        (-21.6754, d8, None),
        (279.5342, 0.379, (1.82114, 24.06)),
        (3.4792, d10, None),  # 10
        (-7.1348, 0.936, (1.79491, 25.63)),
        (-3.7927, 1.3721, None),
        (INF, 0.4, (1.51633, 64.14)),
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8564888B2/embodiment-12")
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
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
