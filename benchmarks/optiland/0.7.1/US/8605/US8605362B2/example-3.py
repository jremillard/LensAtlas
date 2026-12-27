"""US8605362B2/example-3: 17-element wide-angle position of a zoom lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
HALF_FIELD = 39.05

ASPHERES = {6: (12.3663, -5.75816e-07, -3.00768e-10, -1.33166e-11, 2.80156e-14)}  # K, A4 to A10

ROWS = [  # radius, thickness, glass
    (86.5566, 1.6, (1.85026, 32.35)),
    (39.0403, 8.2, (1.49782, 82.51)),
    (-273.4518, 0.1, None),
    (33.7862, 4.8, (1.729157, 54.66)),
    (111.7851, 0.81, None),
    (114.8189, 1, (1.816, 46.62)),
    (10.7372, 5.676, None),
    (-53.6644, 0.8, (1.816, 46.62)),
    (36.5687, 0.2, None),
    (17.823, 4, (1.84666, 23.78)),
    (-53.3504, 0.342, None),
    (-43.0589, 1, (1.834807, 42.72)),
    (33.3093, 29.126, None),
    (INF, 0, None),
    (32.736, 0.8, (1.85026, 32.35)),
    (15.8207, 2.5, (1.59319, 67.9)),
    (-24.5965, 0.1, None),
    (22.9169, 2.5, (1.518601, 69.97)),
    (-20.0347, 0.8, (1.84666, 23.78)),
    (-37.9415, 0.855, None),
    (-31.8905, 0.8, (1.834807, 42.72)),
    (31.4348, 1.419, None),
    (-16.4154, 0.8, (1.834807, 42.72)),
    (39.1141, 1.8, (1.84666, 23.78)),
    (-18.0688, 17.875, None),
    (67.892, 4, (1.49782, 82.51)),
    (-20.3825, 4.416, None),
    (32.0419, 4, (1.49782, 82.51)),
    (-17.2951, 1, (1.85026, 32.35)),
    (-184.446, 27.361752, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8605362B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", 10.3 / 4.7)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(D, is_primary=True)

y, u = lens.paraxial.marginal_ray()  # y[-2], u[-2]: at and after surface 30
out = {"f": value(lens.paraxial.f2()), "bf": -value(y[-2]) / value(u[-2])}
lens.ray_tracer.set_aiming("robust")
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
