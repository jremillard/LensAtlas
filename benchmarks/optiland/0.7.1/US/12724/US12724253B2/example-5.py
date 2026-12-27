"""US12724253B2/example-5: zoom lens, 10 elements, 3.69 to 14.02 mm, f/1.96 to 4.73. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d18
    1: (3.69, 1.96, 55.88, 18.55, 3.71, 0.95),
    2: (7.24, 3.95, None, 10.5, 1.05, 11.66),
    3: (14.02, 4.73, None, 2.44, 10.63, 10.13),
}

ASPHERES = {  # surface: K, A4
    8: (-1.97205, 1.86383e-04),
    9: (-0.869262, 3.02826e-04),
}  # fmt: skip


def rows(d6, d14, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (38.799, 0.71, (1.83481, 42.7)),  # 1
        (9.795, 6.07, None),
        (-14.573, 0.6, (1.7725, 49.6)),
        (13.14, 0.72, None),
        (15.29, 1.94, (1.95906, 17.5)),  # 5
        (104.715, d6, None),
        (INF, 0.14, None),  # 7: stop
        (9.539, 4.38, (1.58313, 59.4)),
        (-45.724, 1.07, None),
        (23.764, 1.48, (1.6968, 55.5)),  # 10
        (-30.067, 0.6, (1.7552, 27.5)),
        (8.475, 1.67, None),
        (13.371, 2.39, (1.552, 70.7)),
        (-11.277, d14, None),
        (-33.738, 0.83, (1.95906, 17.5)),  # 15
        (-14.786, 1.5, None),
        (-12.441, 0.6, (2.0509, 26.9)),
        (-115.47, d18, None),
        (15.567, 1.2, (1.552, 70.7)),
        (184.405, 2.6, None),  # 20
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12724253B2/example-5")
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
