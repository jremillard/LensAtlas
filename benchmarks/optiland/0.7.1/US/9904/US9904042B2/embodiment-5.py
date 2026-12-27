"""US9904042B2/embodiment-5: zoom lens, 12 elements, 4.45 to 206.902 mm, f/2.9 to 6.1. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d19, d21, d23, d25
    1: (4.45, 2.90073, 41.9908, 0.7, 38.0, 4.0137, 4.0, 6.5734, 1.178085),
    2: (30.3448, 4.76104, None, 38.0, 9.1383, 19.7354, 5.0, 2.1399, 1.209709),
    3: (206.9017, 6.09964, None, 65.1258, 1.5, 11.574, 29.4323, 2.5681, 1.124138),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-1.60976, 1.04725e-04, 2.12223e-07, 1.45232e-08, -1.24938e-09),
    14: (0.0, 1.42668e-04, -5.82692e-08, -9.34423e-09, -1.0107e-09),
    22: (0.0, -1.44465e-04, -7.23537e-06, 1.18316e-06, -2.43212e-08),
    23: (0.0, -1.02402e-04, -1.34449e-05, 1.85128e-06, -3.97456e-08),
}  # fmt: skip


def rows(d5, d11, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (101.7487, 1.7, (1.8061, 33.3)),  # 1
        (50.333, 4.7456, (1.497, 81.6)),
        (-605.3968, 0.2, None),
        (46.6192, 3.4519, (1.59282, 68.6)),
        (150.1864, d5, None),  # 5
        (67.977, 1.0, (1.8042, 46.5)),
        (8.2248, 5.3215, None),
        (-17.4826, 0.7, (1.8042, 46.5)),
        (44.7636, 0.2, None),
        (23.2259, 1.8795, (1.94595, 18)),  # 10
        (-191.0307, d11, None),
        (INF, 0.5, None),  # 12: stop
        (10.4437, 2.8884, (1.60602, 57.4)),
        (-29.9132, 1.3748, None),
        (-487.2325, 1.4122, (1.497, 81.6)),  # 15
        (-30.8298, 0.5, (1.8061, 33.3)),
        (11.021, 0.7969, None),
        (17.9494, 2.614, (1.497, 81.6)),
        (-11.5864, d19, None),
        (-75.0218, 1.0, (1.497, 81.6)),  # 20
        (15.8085, d21, None),
        (20.0292, 2.0364, (1.5441, 56.1)),
        (-27.4543, d23, None),
        (INF, 1.0, (1.5168, 64.2)),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9904042B2/embodiment-5")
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
