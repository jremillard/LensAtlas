"""US9316821B2/embodiment-1: zoom lens, 11 elements, 4.87 to 18.504 mm, f/1.44 to 2.3. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d2, d8, d18, d20, d22
    1: (4.8696, 1.44202, 43.0143, 0.5, 29.3406, 3.806, 1.6159, 1.932693),
    2: (9.3938, 1.77795, None, 12.1232, 10.2534, 6.9419, 2.5847, 1.958515),
    3: (18.5044, 2.29525, None, 34.9683, 0.7, 12.9755, 3.7048, 1.922168),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.17088e-05, 3.37962e-07, -2.37415e-09, 5.49658e-12),
    4: (0.0, -3.60222e-05, -3.52002e-07, 1.10512e-08, -1.13987e-10),
    9: (-0.032076, -3.26994e-05, 5.37156e-07, -2.13251e-08, 7.20991e-10),
    10: (0.0, 7.55776e-05, 2.05054e-07, 6.35669e-09, 4.11386e-10),
    18: (0.0, 2.96162e-05, 1.74765e-08, 2.91123e-08, -5.91345e-10),
    20: (0.0, 2.45591e-05, -1.81779e-06, 9.00675e-08, -1.89123e-09),
    21: (0.0, -1.78372e-04, 1.46658e-05, -6.60227e-07, 9.18649e-09),
}  # fmt: skip


def rows(d2, d8, d18, d20, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (216.757, 2.857, (1.48749, 70.4)),  # 1
        (-133.711, d2, None),
        (88.171, 0.75, (1.77448, 48.4)),
        (11.073, 6.173, None),
        (-33.65, 0.5, (1.51377, 61.2)),  # 5
        (40.249, 0.15, None),
        (24.489, 2.5, (2.00272, 19.3)),
        (64.556, d8, None),
        (10.525, 2.795, (1.88589, 39.4)),
        (92.211, 0.15, None),  # 10
        (10.605, 1.859, (1.7447, 51.5)),
        (36.567, 0.5, (1.83644, 22)),
        (6.742, 2.177, None),
        (INF, 0.953, None),  # 14: stop
        (144.002, 1.0, (1.74316, 25.2)),  # 15
        (14.924, 0.75, None),
        (14.324, 1.776, (1.79542, 46.5)),
        (-39.442, d18, None),
        (12.541, 3.0, (1.80271, 46)),
        (42.533, d20, None),  # 20
        (-40.657, 0.75, (1.62804, 33.3)),
        (182.592, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9316821B2/embodiment-1")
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
