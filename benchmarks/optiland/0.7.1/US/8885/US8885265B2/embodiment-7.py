"""US8885265B2/embodiment-7: zoom lens, 6 elements, 5.211 to 19.202 mm, f/3.18 to 6.76. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d14
    1: (5.2112, 3.17642, 37.3205, 11.4626, 3.7446, 2.9547, 0.430969),
    2: (10.0775, 4.48115, None, 4.4527, 8.6675, 2.4783, 0.41095),
    3: (19.2022, 6.76175, None, 0.5, 16.4628, 3.1365, 0.321145),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -3.76884e-04, 1.84567e-05, -1.28366e-05, 2.13253e-06, -1.75595e-07, 7.54326e-09, -1.30608e-10),
    4: (0.0, -7.21627e-04, -4.18052e-05, 2.30883e-06, -6.83542e-08, 1.30107e-09, 0.0, 0.0),
    9: (0.0, -3.78053e-03, 9.2373e-05, -1.6237e-04, 2.39315e-05, -2.65327e-07, 0.0, 0.0),
    11: (0.0, -4.76246e-05, -1.04771e-04, 1.43373e-05, -7.16892e-07, 1.20619e-08, 0.0, 0.0),
    12: (0.0, 3.43749e-04, -1.90347e-04, 2.20451e-05, -1.02586e-06, 1.66745e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (46.2234, 0.4, (1.72916, 54.7)),  # 1
        (4.9997, 1.553, None),
        (7.9986, 1.2951, (1.6355, 23.9)),
        (15.2149, d4, None),
        (INF, -0.2, None),  # 5: stop
        (4.4788, 1.6045, (1.72916, 54.7)),
        (-6.6404, 0.6138, (1.62004, 36.3)),
        (24.5194, 0.3624, None),
        (7.1781, 0.9809, (1.6355, 23.9)),
        (3.6628, d10, None),  # 10
        (44.9132, 1.5684, (1.5431, 56)),
        (-14.1508, d12, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d14, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8885265B2/embodiment-7")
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
