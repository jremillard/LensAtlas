"""US8339713B2/example-4: 17-element zoom at three positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
HALF_FIELD_1 = 14.71

POSITIONS = {  # focal length, F-number, d5, d10, d23, d29
    1: (56.14, 4.6, 3.6, 41.36, 8.52, 39.819051),
    2: (132.11, 4.88, 41.44, 24.57, 7.48, 46.931068),
    3: (294.25, 5.88, 53.94, 2.4, 6.53, 70.894791),
}


def rows(d5, d10, d23, d29):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 29."""
    return [
        (258.8905, 4.4, (1.5168, 64.11)),
        (-258.8904, 0.2, None),
        (72.4673, 2, (1.78472, 25.68)),
        (50.2501, 8.2, (1.497, 81.54)),
        (562.3991, d5, None),
        (-509.8829, 1.2, (1.741, 52.67)),
        (19.4327, 3.82, (1.84666, 23.78)),
        (42.4448, 3.4, None),
        (-46.2794, 1.2, (1.804, 46.57)),
        (25460.037, d10, None),
        (INF, 1.8, None),
        (66.5953, 3.1, (1.6968, 55.52)),
        (-104.3847, 0.2, None),
        (49.3992, 3.1, (1.6968, 55.52)),
        (113.9473, 0.7, None),
        (41.9307, 4.8, (1.497, 81.54)),
        (-61.1741, 1.2, (1.90366, 31.27)),
        (38.7947, 0.2, None),
        (26.214, 4.6, (1.48749, 70.4)),
        (-284.9611, 12.28, None),
        (454.0768, 1, (1.741, 52.67)),
        (16.3073, 2.13, (1.90366, 31.27)),
        (28.3236, d23, None),
        (47.4889, 4.5, (1.68893, 31.07)),
        (-33.4264, 1, (1.74397, 44.85)),
        (-75.4536, 4.03, None),
        (-26.4241, 4, (1.48749, 70.4)),
        (-15.737, 1, (1.801, 34.96)),
        (-37.0102, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0):
    lens = Optic("US8339713B2/example-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == 11,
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
