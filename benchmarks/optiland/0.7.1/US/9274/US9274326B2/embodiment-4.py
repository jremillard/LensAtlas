"""US9274326B2/embodiment-4: zoom lens, 8 elements, 3.4 to 18.818 mm, f/2.48 to 7.16. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14, d18
    1: (3.4, 2.48054, 25.53495, 11.5653, 2.3, 1.6, 0.494437),
    2: (7.9307, 3.84164, None, 3.8226, 3.1791, 4.884, 0.52537),
    3: (18.8178, 7.16168, None, 0.5, 4.5, 12.9653, 0.457725),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, 2.79856e-03, -1.98888e-04, 5.6336e-06, -6.21223e-08, 0.0, 0.0, 0.0),
    4: (0.0, 2.22228e-03, -1.11329e-05, -8.09093e-06, 1.70162e-07, 0.0, 0.0, 0.0),
    5: (0.0, -1.68045e-03, 1.46077e-04, -8.56592e-06, 4.90128e-07, -3.07393e-08, 9.71477e-10, -1.15641e-11),
    6: (0.0, -1.7852e-03, 1.20333e-04, -5.89848e-06, 1.13054e-07, -1.81665e-09, 0.0, 0.0),
    11: (0.0, -4.48727e-03, -1.10044e-03, -4.86559e-04, 7.62243e-06, 9.47513e-07, 0.0, 0.0),
    12: (0.0, 2.05677e-03, -7.60393e-05, -1.02036e-03, 1.05782e-04, 0.0, 0.0, 0.0),
    13: (0.0, -1.72924e-02, 3.53661e-03, -2.40979e-04, 9.59981e-06, 0.0, 0.0, 0.0),
    14: (0.0, -1.77426e-02, 3.72318e-03, -3.3195e-04, 1.6001e-05, 0.0, 0.0, 0.0),
    15: (0.0, -3.36741e-03, 3.91024e-04, -1.46777e-05, 2.12339e-07, 0.0, 0.0, 0.0),
    16: (0.0, -5.18975e-03, 7.71201e-04, -3.63196e-05, 5.98712e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (13.0658, 0.3, (1.72916, 54.7)),  # 1
        (6.6021, 4.0208, None),
        (23.671, 0.3, (1.8047, 41)),
        (5.2311, 1.5636, None),
        (7.1919, 1.2573, (2.102, 16.8)),  # 5
        (9.7518, d6, None),
        (INF, -0.2, None),  # 7: stop
        (3.6529, 2.1874, (1.59282, 68.6)),
        (-10.9302, 0.4, (2.00272, 19.3)),
        (-51.3542, 0.5921, None),  # 10
        (2.9179, 0.6, (1.52996, 55.8)),
        (2.6197, d12, None),
        (11.9975, 0.6, (1.52996, 55.8)),
        (5.1618, d14, None),
        (22.1042, 2.0075, (1.52996, 55.8)),  # 15
        (-11.5117, 0.31, None),
        (INF, 0.6, (1.5168, 64.2)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9274326B2/embodiment-4")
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
