"""US7593165B2/example-4: twelve-element zoom at three positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
HALF_FIELD_1 = 38.679

POSITIONS = {  # focal length, F-number, d5, d11, d18, d20, d24
    1: (5.045, 3.319, 0.5, 22.5268, 2.0, 2.9553, 1.200269),
    2: (17.458, 4.418, 12.9192, 9.262, 4.0756, 6.1853, 1.200811),
    3: (58.728, 5.0, 22.5453, 0.8366, 5.8458, 6.9681, 1.202986),
}

ASPHERES = {  # K, A4, A6, A8, A10
    19: (0, -3.1598e-03, 2.1518e-04, -9.6653e-06, 4.5571e-07),
    20: (0, -3.5151e-03, 2.1234e-04, -1.3183e-05, 5.0721e-07),
    21: (0, 1.1121e-03, 2.1813e-05, -7.5652e-07, 1.8315e-08),
    22: (0, 1.0148e-03, 2.0422e-05, -2.0878e-07, 1.953e-08),
}


def rows(d5, d11, d18, d20, d24):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 24."""
    return [
        (49.581, 1.5, (1.84666, 23.78)),
        (24.866, 4.8, (1.48749, 70.45)),
        (372.943, 0.1, None),
        (25.063, 3.4, (1.8042, 46.49)),
        (86.853, d5, None),
        (73.579, 0.9, (1.7725, 49.65)),
        (8.015, 4, None),
        (-30.295, 0.7, (1.6968, 55.48)),
        (10.019, 1.4, None),
        (12.047, 1.9, (1.92286, 20.88)),
        (26.718, d11, None),
        (31.858, 1.4, (1.8042, 46.49)),
        (-25.745, 0.25, None),
        (INF, 0.87, None),
        (9.234, 2.4, (1.58913, 61.24)),
        (-8.979, 2.5, (1.8061, 40.73)),
        (5.524, 3.7, (1.56883, 56.04)),
        (-10.018, d18, None),
        (14.947, 0.8, (1.607, 27.1)),
        (4.428, d20, None),
        (23.664, 3.6, (1.53048, 55.72)),
        (-10.717, 2.464, None),
        (INF, 1.1, (1.5168, 64.2)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0):
    lens = Optic("US7593165B2/example-4")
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
            is_stop=i == 14,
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
for p, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number, HALF_FIELD_1 if p == 1 else 0.0)
    out[f"f_{p}"] = value(lens.paraxial.f2())
    y, u = lens.paraxial.marginal_ray()
    out[f"bf_{p}"] = -value(y[-2]) / value(u[-2])
    if p == 1:
        lens.ray_tracer.set_aiming("robust")
        out["ih_1"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
