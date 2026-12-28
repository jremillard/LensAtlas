"""US9995925B2/embodiment-5: three-element viewing lens at three stop distances. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
EPD = 45.0 / 12.86

POSITIONS = {1: (43.74, 10.0), 2: (37.62, 20.0), 3: (33.62, 26.0)}  # half field, d1


def rows(d1):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 7."""
    return [
        (INF, d1, None),
        (157.671, 17.71, (1.816, 46.6)),
        (-44.74, 3.0, None),
        (-37.87, 4.0, (1.84666, 23.8)),
        (-71.835, 0.15, None),
        (245.302, 19.82, (1.53156, 55.8)),
        (-50.0, 30.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, angle):
    lens = Optic("US9995925B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i == 6:
            extra = {
                "surface_type": "even_asphere",
                "conic": 0.0,
                # starts with r^2
                "coefficients": [
                    0.0,
                    -6.54253e-06,
                    1.40751e-08,
                    -2.07698e-11,
                    1.41217e-14,
                    -3.58207e-18,
                ],
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == 1,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for number, (angle, d1) in POSITIONS.items():
    lens = build(rows(d1), angle)
    y, u = lens.paraxial.marginal_ray()
    out[f"f_{number}"] = value(lens.paraxial.f2())
    out[f"bf_{number}"] = -value(y[-2]) / value(u[-2])
    lens.ray_tracer.set_aiming("robust")
    out[f"ih_{number}"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
