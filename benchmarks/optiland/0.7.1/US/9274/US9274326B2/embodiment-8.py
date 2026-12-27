"""US9274326B2/embodiment-8: zoom lens, 8 elements, 3.362 to 15.677 mm, f/3.22 to 7.18. Optiland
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
    1: (3.3625, 3.22437, 32.10765, 12.7263, 2.8234, 2.283, 0.498999),
    2: (7.2572, 4.49045, None, 4.4252, 3.1652, 5.2245, 0.529729),
    3: (15.677, 7.18257, None, 0.5, 4.251, 11.0231, 0.472135),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -4.48117e-03, 3.25755e-04, -1.13041e-05, 1.79883e-07, -1.00756e-09, 0.0, 0.0),
    4: (0.0, -4.28795e-03, 2.92617e-04, -7.2178e-06, 3.54352e-08, 0.0, 0.0, 0.0),
    5: (0.0, -2.11899e-04, 3.38194e-05, -4.93255e-06, 3.78156e-07, -2.32827e-08, 8.83376e-10, -1.47055e-11),
    6: (0.0, -5.8113e-04, 8.55558e-05, -9.17056e-06, 3.97899e-07, -7.09442e-09, 0.0, 0.0),
    11: (0.0, -5.48904e-03, 7.59798e-04, 1.7973e-04, -1.15141e-05, 9.47513e-07, 0.0, 0.0),
    12: (0.0, 1.65468e-03, 1.7131e-03, 1.4888e-04, 4.57085e-05, 0.0, 0.0, 0.0),
    13: (0.0, -6.63388e-03, 2.5292e-03, -4.80569e-05, -7.76933e-06, -1.20178e-19, 0.0, 0.0),
    14: (0.0, -5.46239e-03, 2.09281e-03, -6.75217e-05, 4.08703e-08, -6.14282e-19, 0.0, 0.0),
    15: (0.0, -7.25468e-03, 9.4119e-04, -3.92942e-05, 5.49659e-07, 0.0, 0.0, 0.0),
    16: (0.0, -8.46392e-03, 9.62834e-04, -3.97087e-05, 4.93654e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (15.2032, 0.3, (1.883, 40.8)),  # 1
        (6.0907, 3.764, None),
        (18.3096, 0.3, (1.8047, 41)),
        (5.9926, 0.6227, None),
        (7.0291, 1.3132, (2.102, 16.8)),  # 5
        (9.9976, d6, None),
        (INF, -0.2, None),  # 7: stop
        (3.3583, 1.8775, (1.59282, 68.6)),
        (-55.7037, 0.4, (2.00272, 19.3)),
        (16.7317, 0.547, None),  # 10
        (13.4311, 0.6, (1.52996, 55.8)),
        (-109.9386, d12, None),
        (-11.8751, 0.6, (1.52996, 55.8)),
        (-36.8637, d14, None),
        (-19.1167, 0.6366, (1.52996, 55.8)),  # 15
        (-311.25, 0.31, None),
        (INF, 0.6, (1.5168, 64.2)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9274326B2/embodiment-8")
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
