"""US9274326B2/embodiment-5: zoom lens, 7 elements, 3.34 to 15.561 mm, f/3.02 to 7.17. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14, d16
    1: (3.3398, 3.01623, 35.09915, 11.8558, 3.7, 2.6, 0.519749),
    2: (7.2019, 4.26483, None, 3.8851, 7.2529, 3.3978, 0.528069),
    3: (15.5612, 7.17231, None, 0.5, 17.516, 2.6, 0.502954),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -6.56376e-04, 1.17944e-04, -4.41215e-06, 4.97553e-08, 0.0, 0.0, 0.0),
    4: (0.0, -1.68637e-03, 3.01662e-04, -1.17333e-05, 1.54893e-07, 0.0, 0.0, 0.0),
    5: (0.0, -1.62689e-03, 1.96202e-04, -1.42366e-05, 5.41392e-07, -2.55425e-08, 1.15348e-09, -1.9044e-11),
    6: (0.0, -1.14278e-03, 1.38776e-04, -1.35566e-05, 4.65604e-07, -4.13472e-09, 0.0, 0.0),
    11: (0.0, -8.66551e-03, -9.32939e-04, 8.25287e-06, -5.43877e-06, 9.47513e-07, 0.0, 0.0),
    12: (0.0, -7.81908e-03, -1.34816e-03, 4.93491e-05, -5.102e-06, 0.0, 0.0, 0.0),
    13: (0.0, 1.93926e-03, -3.03323e-04, 1.72439e-05, -2.97228e-07, 0.0, 0.0, 0.0),
    14: (0.0, 2.76253e-03, -3.67896e-04, 1.81351e-05, -2.60658e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (36.3356, 0.3, (1.72916, 54.7)),  # 1
        (6.672, 3.4365, None),
        (2000.0, 0.3, (1.8047, 41)),
        (9.1169, 0.91, None),
        (7.7702, 1.3374, (2.102, 16.8)),  # 5
        (11.5464, d6, None),
        (INF, -0.2, None),  # 7: stop
        (4.0923, 2.4532, (1.59282, 68.6)),
        (-8.679, 0.4, (2.00272, 19.3)),
        (-14.1812, 0.15, None),  # 10
        (3.9441, 0.6, (1.6069, 27)),
        (2.7513, d12, None),
        (-319.3402, 1.1009, (1.52996, 55.8)),
        (-14.4735, d14, None),
        (INF, 0.6, (1.5168, 64.2)),  # 15
        (INF, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9274326B2/embodiment-5")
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
