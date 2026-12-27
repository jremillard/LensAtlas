"""US8023814B2/example-1: zoom lens, 18 elements, 14.492 to 135.307 mm, f/4 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d12, d14, d32, d34
    1: (14.4919, 4.00318, 39.8611, 0.6596, 2.8371, 18.4343, 9.4488, 2.805257),
    2: (44.3151, 5.40622, None, 22.541, 3.0868, 8.8238, 27.6589, 2.8311),
    3: (135.307, 5.99766, None, 41.6141, 6.1035, 2.7427, 41.7998, 2.866695),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-0.95178, 2.71746e-05, -1.19865e-08, -8.37911e-10, 5.57759e-12, -1.15782e-14),
    13: (0.0, -3.91729e-05, 1.79189e-06, -3.1308e-08, 1.39737e-10, 2.27477e-12),
    14: (-0.179163, -4.45555e-05, 2.19191e-06, -5.22554e-08, 5.17499e-10, -1.04173e-13),
    16: (0.0, -1.12821e-05, 1.40905e-07, -2.71306e-09, -7.19478e-11, -7.19829e-15),
    17: (0.0, 2.44778e-05, -3.84078e-08, 1.18435e-09, -1.10289e-10, 7.33811e-15),
    22: (0.0, 1.81139e-05, -5.84158e-08, 6.50501e-09, -6.84134e-11, 0.0),
}  # fmt: skip


def rows(d5, d12, d14, d32, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (93.2916, 1.4973, (1.84666, 23.8)),  # 1
        (50.8268, 7.1018, (1.497, 81.6)),
        (-850.0152, 0.15, None),
        (47.7933, 5.1843, (1.713, 53.9)),
        (149.4707, d5, None),  # 5
        (76.0516, 0.1, (1.51358, 51.6)),
        (53.7946, 1.1, (1.883, 40.8)),
        (11.9002, 6.3073, None),
        (-20.0712, 0.8303, (1.883, 40.8)),
        (-51.3087, 0.8705, None),  # 10
        (31.5217, 3.394, (1.94595, 18)),
        (-51.5931, d12, None),
        (-19.6688, 1.2004, (1.8047, 41)),
        (129.8876, d14, None),
        (INF, 0.8456, None),  # 15: stop
        (23.6563, 3.0298, (1.6935, 53.2)),
        (-55.4365, 2.592, None),
        (15.0864, 3.2503, (1.713, 53.9)),
        (-200.7579, 0.8102, (2.00069, 25.5)),
        (15.2607, 1.9105, None),  # 20
        (31.2749, 5.9148, (1.59201, 67)),
        (-20.3877, 0.8991, None),
        (88.685, 2.9687, (1.80518, 25.5)),
        (-13.7304, 0.8, (1.83481, 42.7)),
        (16.6551, 2.3502, None),  # 25
        (23.2778, 4.1935, (1.497, 81.6)),
        (-14.9924, 0.8, (1.83481, 42.7)),
        (-57.8016, 1.3589, None),
        (-14.16, 0.8, (1.72916, 54.7)),
        (-26.5825, 0.1, None),  # 30
        (32.3617, 3.2007, (1.5168, 64.2)),
        (-81.5546, d32, None),
        (INF, 4.2, (1.5168, 64.2)),
        (INF, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8023814B2/example-1")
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
