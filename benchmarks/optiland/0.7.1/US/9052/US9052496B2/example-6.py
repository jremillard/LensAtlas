"""US9052496B2/example-6: 13-element zoom lens at three positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

POSITIONS = [  # focal length, F-number, half field, d5, d11, d19, d23
    (12.253, 3.9, 42.25, 0.5, 30.131, 1.852, 1.792),
    (34.01, 5.5, 17.65, 18.216, 15.295, 3.902, 17.765),
    (146.736, 6.2, 4.2, 50.139, 1.2, 7.988, 21.173),
]

ASPHERES = {  # K, A4, A6, A8, A10, A12
    8: (0.0, -3.5858e-05, 2.4861e-07, 4.94e-09, -3.3927e-11, 0),
    9: (0.0, -4.134e-05, 2.559e-07, 4.4168e-09, -3.1422e-11, 0),
    13: (0.0, -5.2983e-05, 2.0253e-07, -1.2792e-08, 2.8958e-10, -4.25e-12),
    14: (0.0, -6.2854e-05, 8.4558e-07, -1.8324e-08, 2.5748e-10, -3.5919e-12),
    18: (0.0, -2.1016e-04, 2.4063e-06, -4.7736e-08, 2.1412e-10, 0),
    19: (0.0, 1.3521e-04, 2.7443e-06, -4.1225e-08, 4.3064e-10, 0),
    22: (0.0, -9.6701e-05, -6.1207e-06, -1.9986e-08, -8.1834e-10, 0),
    23: (0.0, -9.4077e-05, -5.7209e-06, 2.0088e-08, -6.4909e-10, 0),
    24: (0.0, -8.6723e-05, 3.9573e-07, 1.7241e-10, -4.8654e-12, 0),
    25: (0.0, -6.4671e-05, 2.1758e-07, 1.5033e-09, -7.8307e-12, 0),
}


def rows(d5, d11, d19, d23):
    """(radius, thickness, (index, Abbe number)) for surfaces 1 to 25."""
    return [
        (53.869, 1.4, (2.001, 29.13)),
        (41.489, 6.5, (1.497, 81.61)),
        (385.67, 0.1, None),
        (55.99, 3.651, (1.497, 81.61)),
        (183.826, d5, None),
        (133.074, 1.2, (1.883, 40.76)),
        (13, 6.752, None),
        (-22.448, 1.1, (1.72903, 54.04)),
        (78.775, 0.3, None),
        (50.097, 2.524, (1.94595, 17.98)),
        (-118.907, d11, None),
        (INF, 1, None),  # stop
        (10.006, 3.182, (1.497, 81.54)),
        (50.035, 3.296, None),
        (21, 5.711, (1.651, 56.16)),
        (-8.556, 0.8, (1.883, 40.76)),
        (19.506, 0.2, None),
        (10.218, 2.8, (1.58313, 59.38)),
        (-47.461, d19, None),
        (50.425, 1, (1.6968, 55.53)),
        (10.296, 2.136, None),
        (-43.475, 1.2, (1.53071, 55.69)),
        (-98.704, d23, None),
        (-236.932, 4.726, (1.4971, 81.56)),
        (-18.026, 14.729, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angles):
    lens = Optic("US9052496B2/example-6")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {"surface_type": "even_asphere", "conic": conic, "coefficients": [0.0, *terms]}
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == 12,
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
    y, u = lens.paraxial.marginal_ray()
    out[f"bf_{number}"] = -value(y[-2]) / value(u[-2])
    if number == 1:
        out["ih_1"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
