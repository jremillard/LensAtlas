"""US8503093B2/example-3: 6-element zoom lens at three positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

POSITIONS = [  # focal length, F-number, half field, d4, d10, d12
    (4.11, 2.78, 39.12, 12.279, 3.943, 1.447),
    (8.92, 4.19, 20.26, 4.775, 8.705, 1.628),
    (19.37, 7.27, 9.53, 1.295, 19.542, 2.109),
]

ASPHERES = {  # K, A4, A6, A8, A10
    3: (4.7302, -4.55676e-04, -8.70426e-05, 5.22458e-06, -1.40954e-07),
    4: (0.0, -7.90538e-04, -4.08518e-05, 2.11308e-06, 8.73038e-09),
    6: (-0.9952, -8.48165e-05, 0, 0, 0),
    12: (0.0, 7.94093e-04, -3.86107e-05, 1.29274e-06, 0),
}
CONICS = {7: -5.6337}


def rows(d4, d10, d12):
    """(radius, thickness, (index, Abbe number)) for surfaces 1 to 16."""
    return [
        (-52.0251, 0.7, (1.755, 52.34)),
        (4.567, 1.1, None),
        (9.5432, 1.9, (1.6074, 27)),
        (139.553, d4, None),
        (INF, -0.4, None),  # stop
        (4.5356, 1.45, (1.49589, 82.24)),
        (-9.4539, 0.1, None),
        (4.5045, 1.4, (1.83481, 42.73)),
        (20.7499, 0.4, (1.90366, 31.27)),
        (2.7081, d10, None),
        (1000, 1.7, (1.53153, 55.95)),
        (-8.3201, d12, None),
        (INF, 0.21, (1.5168, 63.88)),
        (INF, 0.3, None),
        (INF, 0.5, (1.5168, 63.88)),
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angles):
    lens = Optic("US8503093B2/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {"surface_type": "even_asphere", "conic": conic, "coefficients": [0.0, *terms]}
        elif i in CONICS:
            extra = {"conic": CONICS[i]}
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == 5,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    for angle in angles:
        lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for number, (focal, f_number, angle, *spaces) in enumerate(POSITIONS, start=1):
    lens = build(rows(*spaces), focal / f_number, (0, angle))
    lens.ray_tracer.set_aiming("robust")
    out[f"f_{number}"] = value(lens.paraxial.f2())
    # Cut after surface 12, the paraxial focus is the back focus without the plates, in air.
    y, u = build(rows(*spaces)[:12], focal / f_number, (0,)).paraxial.marginal_ray()
    out[f"bf_{number}"] = -value(y[-2]) / value(u[-2])
    if number == 1:
        out["ih_1"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
