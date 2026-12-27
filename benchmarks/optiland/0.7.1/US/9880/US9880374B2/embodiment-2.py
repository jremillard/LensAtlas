"""US9880374B2/embodiment-2: twenty-element telephoto zoom at three positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
F_NUMBER = 4.12
HALF_FIELD_1 = 16.052

POSITIONS = {  # focal length, d5, d8, d15
    1: (71.778, 4.477, 2.0, 10.004),
    2: (100.01, 26.116, 4.884, 7.121),
    3: (146.226, 38.094, 10.004, 2.0),
}

ASPHERES = {  # K, A4, A6, A8, A10
    22: (0, -8.4644e-06, -1.3698e-08, 1.9828e-10, -9.3027e-13),
    23: (0, 2.1489e-06, -2.695e-08, 2.2427e-10, -1.0171e-12),
}


def rows(d5, d8, d15):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 37."""
    return [
        (137.195, 2, (1.8042, 46.5)),
        (53.836, 8.857, (1.497, 81.61)),
        (1361.666, 0.2, None),
        (80.735, 7.575, (1.437, 95.1)),
        (-245.237, d5, None),
        (-187.353, 1.5, (1.8, 29.84)),
        (32.151, 4.633, (1.9537, 32.32)),
        (-156.561, d8, None),
        (-1002.391, 1.2, (1.8348, 42.72)),
        (24.352, 3.225, None),
        (26.61, 4.074, (1.9212, 23.96)),
        (-101.611, 1.2, (1.8061, 40.73)),
        (35.117, 2.923, None),
        (-35.554, 1.233, (1.9004, 37.37)),
        (-570.719, d15, None),
        (59.462, 3.163, (1.9108, 35.25)),
        (-90.336, 2, None),
        (INF, 8.042, None),
        (32.198, 5.422, (1.497, 81.61)),
        (-31.031, 1.5, (1.9212, 23.96)),
        (41.197, 2.953, None),
        (42.146, 4.358, (1.5831, 59.46)),
        (-44.94, 7.002, None),
        (134.487, 2.649, (2.0006, 25.46)),
        (-86.916, 3.524, None),
        (49.222, 4.127, (1.8467, 23.78)),
        (-93.877, 1, (1.9108, 35.25)),
        (25, 1.805, None),
        (132.747, 1, (1.9108, 35.25)),
        (46.194, 9.428, None),
        (99.159, 4.553, (1.6477, 33.84)),
        (-61.91, 0.388, None),
        (221.563, 5.513, (1.497, 81.61)),
        (-26.088, 1.2, (1.6385, 55.45)),
        (56.87, 31.77, None),
        (INF, 2.5, (1.5168, 64.2)),
        (INF, 1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0):
    lens = Optic("US9880374B2/embodiment-2")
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
            is_stop=i == 18,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    if angle:
        lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for p, (focal, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / F_NUMBER, HALF_FIELD_1 if p == 1 else 0.0)
    out[f"f_{p}"] = value(lens.paraxial.f2())
    # Back focus in air: the lens cut after surface 35, the last one with power.
    front = build(rows(*spaces)[:35], focal / F_NUMBER)
    y, u = front.paraxial.marginal_ray()
    out[f"bf_{p}"] = -value(y[-2]) / value(u[-2])
    if p == 1:
        lens.ray_tracer.set_aiming("robust")
        out["ih_1"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
