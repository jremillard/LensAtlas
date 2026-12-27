"""US9798116B2/example-4: five-element phone lens with an aspheric plate. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

A = (1.544, 55.57)
B = (1.639, 23.23)
ROWS = [  # radius, thickness, glass, K, A4 to A16
    (INF, -0.286, None),
    (1.65, 0.521, A, 0, 3.354e-03, 3.47e-02, -5.526e-02, -3.851e-03, 9.69e-02, -7.427e-02, 0),
    (7.066, 0.111, None, -7.475, -7.819e-02, 1.081e-01, -8.402e-02, -1.685e-02, 4.309e-02, -3.524e-02, 0),
    (2.822, 0.231, B, -20.94, -1.256e-01, 1.128e-01, 1.636e-02, -1.433e-01, 4.47e-02, 2.068e-02, 0),
    (1.779, 0.458, None, -8.011, -4.335e-03, 2.455e-02, 1.38e-01, -2.363e-01, 1.597e-01, -2.579e-02, 0),
    (-17.526, 0.398, A, 0, -1.037e-01, -3.601e-02, 4.126e-02, -3.437e-03, 2.051e-02, 6.025e-02, -4.566e-02),
    (-2.62, 0.43, None, 3.556, -2.577e-02, -4.613e-02, 3.264e-02, 4.496e-02, -2.869e-03, 1.378e-03, 0),
    (-0.804, 0.266, B, -4.025, -8.271e-02, -1.035e-02, 1.207e-01, -4.711e-02, -7.559e-03, 3.198e-03, 6.086e-04),
    (-1.18, 0.02, None, -0.724, 1.085e-01, -3.412e-02, 2.249e-02, 9.528e-03, -3.216e-03, -2.665e-03, 7.748e-04),
    (INF, 0.2, (1.535, 55.66), 0, -3.606e-03, -1.727e-03, 2.75e-04, 0, 0, 0, 0),
    (INF, 0.02, None, 0, -2.031e-04, 6.968e-04, -2.901e-04, 0, 0, 0, 0),
    (1.792, 1.159, A, -18.39, -1.157e-01, 6.678e-02, -4.187e-02, 2.106e-02, -5.887e-03, 8.236e-04, -4.567e-05),
    (1.864, 0.54, None, -8.627, -4.818e-02, 1.854e-02, -7.614e-03, 2.17e-03, -3.844e-04, 3.819e-05, -1.593e-06),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.535, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows):
    lens = Optic("US9798116B2/example-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        extra = {}
        if shape:
            conic, *terms = shape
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
            is_stop=i == 1,
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    # F-number not needed for the chief ray; the pupil size only sets the paraxial ray.
    lens.set_aperture("EPD", 1.0)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=36.0)
    lens.wavelengths.add(D, is_primary=True)
    return lens


lens = build(ROWS)
out = {"f": value(lens.paraxial.f2())}
# Cut after surface 13: the back focus with the plate as air.
y, u = build(ROWS[:13]).paraxial.marginal_ray()
out["bf"] = -value(y[-2]) / value(u[-2])
lens.ray_tracer.set_aiming("robust")
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
