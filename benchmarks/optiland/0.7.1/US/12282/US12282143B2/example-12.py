"""US12282143B2/example-12: zoom lens, 15 elements, 18.543 to 116.824 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d22
    1: (18.543, 4.12, 41.4, 1.024, 32.659, 1.036, 21.096),
    2: (116.824, 4.12, None, 32.699, 0.984, 12.52, 9.612),
}

ASPHERES = {  # surface: K, A4, A5, ... A20
    6: (0.0, 3.880123e-05, 0.0, -5.6900825e-07, 0.0, 4.3917453e-09, 0.0, -2.2424006e-11, 0.0, 1.8514405e-13, 0.0, -2.0051826e-15, 0.0, 1.2748165e-17, 0.0, -3.9933064e-20, 0.0, 4.8900316e-23),
    7: (0.0, 3.3656427e-05, 0.0, -1.4294659e-07, 0.0, -3.8784815e-08, 0.0, 2.0176117e-09, 0.0, -5.7594721e-11, 0.0, 9.8057171e-13, 0.0, -9.7878612e-15, 0.0, 5.2732228e-17, 0.0, -1.1837027e-19),
    15: (0.0, 2.0307555e-05, -3.0112422e-05, 1.2191246e-05, -2.9245884e-06, 5.25033e-07, -8.9479579e-08, 1.2547283e-08, -7.5157192e-10, -7.0521902e-11, 1.3255052e-11, -4.6010621e-13, -2.3082692e-14, 1.3452698e-15, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 7.7796921e-05, -2.7501361e-05, 1.1436649e-05, -2.655976e-06, 3.615972e-07, -3.0283257e-08, 1.9244296e-09, -8.33078e-11, 1.3829034e-11, -7.6547399e-12, 1.4005925e-12, -1.0483595e-13, 2.8255382e-15, 0.0, 0.0, 0.0, 0.0),
    23: (0.0, -1.0898849e-06, 0.0, -2.0426127e-07, 0.0, 7.2614854e-09, 0.0, -1.6987159e-10, 0.0, 2.304638e-12, 0.0, -2.0062419e-14, 0.0, 1.1021853e-16, 0.0, -3.5321513e-19, 0.0, 4.5313413e-22),
    24: (0.0, 1.2875733e-06, 0.0, 2.3215304e-07, 0.0, -1.3374335e-08, 0.0, 3.7415668e-10, 0.0, -6.268566e-12, 0.0, 6.3134017e-14, 0.0, -3.780463e-16, 0.0, 1.2407686e-18, 0.0, -1.7502257e-21),
}  # fmt: skip


def rows(d5, d13, d19, d22):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (80.73777, 1.86, (1.89286, 20.36)),  # 1
        (50.42733, 8.616, (1.59282, 68.62)),
        (486.0301, 0.12, None),
        (49.50975, 5.202, (1.76385, 48.49)),
        (147.56883, d5, None),  # 5
        (217.62896, 1.5, (1.85135, 40.1)),
        (13.84079, 6.309, None),
        (-31.81968, 0.8, (1.76385, 48.49)),
        (82.79214, 0.122, None),
        (32.80413, 4.243, (1.84053, 23.16)),  # 10
        (-31.75242, 0.63, None),
        (-23.00519, 0.8, (1.883, 40.76)),
        (-237.20953, d13, None),
        (INF, 1.201, None),  # 14: stop
        (18.00025, 4.502, (1.4971, 81.56)),  # 15
        (-48.10314, 0.643, None),
        (28.69251, 0.857, (1.8998, 35.93)),
        (12.61144, 6.964, (1.53775, 74.7)),
        (-24.38483, d19, None),
        (-97.88956, 2.392, (1.89999, 22.1)),  # 20
        (-15.72326, 0.81, (1.84712, 36.8)),
        (22.41638, d22, None),
        (-207.38552, 4.84, (1.58313, 59.38)),
        (-22.58983, 7.972, None),
        (-21.89704, 0.801, (1.96769, 18.52)),  # 25
        (-45.69967, 0.124, None),
        (184.44109, 3.668, (1.51215, 52.72)),
        (-47.61173, 14.103, None),
        (INF, 2.85, (1.51633, 64.14)),
        (INF, 1.036, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12282143B2/example-12")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
