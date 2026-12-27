"""US8279531B2/table-2: zoom lens, 9 elements, 5.06 to 22.062 mm, f/3.42 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d7, d15, d17, d21
    1: (5.06, 3.42032, 41.0733, 16.8199, 3.8, 2.8093, 0.36928),
    2: (10.9698, 5.37244, None, 8.0052, 5.5758, 9.8482, 0.372278),
    3: (22.0617, 6.0997, None, 0.9, 13.1619, 9.3673, 0.398591),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.49464e-04, -1.58314e-06, 4.17563e-09, -4.79826e-10),
    9: (-0.582917, 1.30605e-04, 1.98173e-08, 9.67527e-08, 9.66103e-10),
    14: (0.0, -1.03877e-03, -5.4019e-06, -9.66942e-07, 0.0),
    16: (0.0, 8.21295e-05, -1.4907e-05, 1.34122e-06, 0.0),
    18: (0.0, 8.39781e-05, -2.02414e-06, -2.87245e-07, 0.0),
    19: (0.0, 4.71514e-04, -1.90431e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d17, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (65.9877, 0.7, (1.8047, 41)),  # 1
        (10.4292, 2.15, None),
        (INF, 8.7, (1.84666, 23.8)),
        (INF, 2.2588, None),
        (-6.7395, 0.4, (1.72916, 54.7)),  # 5
        (-156.1185, 1.3569, (1.84666, 23.8)),
        (-13.2992, d7, None),
        (INF, -0.2, None),  # 8: stop
        (6.9601, 2.3736, (1.51443, 63.3)),
        (-58.4067, 0.4796, None),  # 10
        (10.6045, 2.4111, (1.497, 81.6)),
        (-13.185, 0.4, (1.8061, 33.3)),
        (11.0146, 0.5234, None),
        (14.6387, 1.7254, (1.51443, 63.3)),
        (-13.7059, d15, None),  # 15
        (-21.978, 0.7, (1.60602, 57.4)),
        (7.8367, d17, None),
        (14.9253, 3.192, (1.60602, 57.4)),
        (-15.1979, 3.0, None),
        (INF, 0.9, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8279531B2/table-2")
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
