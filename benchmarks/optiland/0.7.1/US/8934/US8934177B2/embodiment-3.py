"""US8934177B2/embodiment-3: fourteen-element zoom at three positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

POSITIONS = {  # focal length, F-number, half field, d5, d10, d19, d21, d23, d25
    1: (46.3498, 4.12039, 13.293, 1.314, 26.7846, 2.6023, 24.263, 1.5, 15.04967),
    2: (88.7103, 4.94458, 6.8442, 14.9096, 13.189, 6.1759, 17.7843, 4.4051, 15.049166),
    3: (169.7501, 5.7685, 3.5698, 27.0551, 1.0435, 2.6, 16.9458, 8.8195, 15.047525),
}

ASPHERES = {  # K, A4 to A10
    11: (0, -1.53017e-05, -2.77884e-08, -4.66255e-10, -1.11845e-11),
    12: (0, 4.36828e-06, 5.32333e-08, -2.5416e-09, 1.79282e-12),
    17: (0, -2.1599e-05, 1.15735e-07, -4.20116e-09, 3.761e-11),
}


def rows(d5, d10, d19, d21, d23, d25):
    """radius, thickness, (index, Abbe number) or None for surfaces 1 to 25."""
    return [
        (54.3586, 4.1439, (1.48749, 70.4)),
        (-293.249, 0.15, None),
        (36.9023, 1, (1.85026, 32.3)),
        (24.73, 5, (1.497, 81.6)),
        (116.9458, d5, None),
        (299.485, 0.8, (1.8061, 33.3)),
        (13.1567, 2.5244, (1.94595, 18)),
        (24.7543, 1.7804, None),
        (-40.0373, 0.7, (1.8042, 46.5)),
        (95.3652, d10, None),
        (18.214, 4.9477, (1.73077, 40.5)),
        (-254.8119, 1.7496, None),
        (INF, 1.5, None),
        (52.1315, 0.8, (1.90366, 31.3)),
        (12.5104, 3.6922, (1.48749, 70.4)),
        (41.6489, 1.6, None),
        (22.312, 4.853, (1.58913, 61.3)),
        (-21.7936, 0.7, (1.76182, 26.6)),
        (-34.451, d19, None),
        (41.835, 0.7, (1.7725, 49.6)),
        (15.8118, d21, None),
        (-27.3141, 0.8, (1.8042, 46.5)),
        (95.6058, d23, None),
        (51.1383, 4.0438, (1.84666, 23.8)),
        (-54.8638, d25, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8934177B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],
            }  # starts with r^2
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            is_stop=i == 13,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for name, (focal, f_number, angle, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number, angle)
    out[f"f_{name}"] = value(lens.paraxial.f2())
    y, u = lens.paraxial.marginal_ray()
    out[f"bf_{name}"] = -value(y[-2]) / value(u[-2])
    lens.ray_tracer.set_aiming("robust")
    out[f"ih_{name}"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
