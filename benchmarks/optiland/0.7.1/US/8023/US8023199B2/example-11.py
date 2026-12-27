"""US8023199B2/example-11: zoom lens, 6 elements, 4.53 to 21.74 mm, f/3.5 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d12
    1: (4.53, 3.5, 33.355, 20.89, 9.17),
    2: (9.8, 4.73, None, 7.71, 14.58),
    3: (21.74, 6.0, None, 1.5, 26.83),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.96735e-04, -5.86402e-06, 2.68139e-08, 0.0),
    2: (-3.135, 1.06684e-03, 3.90797e-07, 1.06988e-07, 5.40454e-09),
    3: (0.0, -4.60151e-04, 0.0, 0.0, 0.0),
    4: (0.0, -3.68226e-04, -5.80043e-06, -1.2768e-07, 0.0),
    6: (-0.454, -1.98428e-05, 3.40216e-05, -5.53012e-06, 7.546e-07),
    7: (0.0, 5.25522e-04, 3.55408e-05, -4.55674e-06, 9.08474e-07),
    8: (0.0, -6.1507e-05, 7.18222e-06, -8.3523e-07, 0.0),
    10: (0.0, 4.45145e-04, 1.61644e-05, 5.46733e-06, 0.0),
    11: (0.0, 1.64232e-04, 9.08926e-05, 5.96204e-06, 0.0),
    12: (0.0, -7.61266e-04, 3.7679e-05, -5.95767e-06, 0.0),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-20.941, 0.7, (1.85135, 40.1)),  # 1
        (6.7, 1.52, None),
        (13.067, 2.0, (2.0017, 20.6)),
        (55.782, d4, None),
        (INF, 0.3, None),  # 5: stop
        (5.409, 2.0, (1.6516, 58.55)),
        (-26.684, 0.1, None),
        (46.622, 1.75, (1.902, 25.1)),
        (-25.074, 0.6, (1.90366, 31.32)),
        (4.726, 0.6, None),  # 10
        (9.779, 1.8, (1.497, 81.54)),
        (-9.725, d12, None),
        (INF, 0.4, (1.51633, 64.14)),
        (INF, 0.4, None),
        (INF, 0.4, (1.517, 64.2)),  # 15
        (INF, 0.36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8023199B2/example-11")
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
