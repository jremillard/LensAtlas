"""US8873160B2/example-9: thirteen-element telephoto lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
HALF_FIELD = 7.655
EPD = 84.2 / 3.5

ROWS = [  # radius, thickness, glass
    (736.85, 4.5, (1.64231, 33.31)),
    (-49.055, 0.1, None),
    (57.047, 3.59, (1.62409, 40.42)),
    (-413.948, 1.3, None),
    (-52.542, 1.6, (1.85354, 25.99)),
    (730.454, 0.1, None),
    (24.765, 4.06, (1.49199, 69.72)),
    (112.273, 6.03, None),
    (115.684, 1.2, (1.71077, 55.33)),
    (14.935, 3.02, None),
    (-83.024, 1.2, (1.63934, 41.67)),
    (14.728, 3.07, (1.8642, 40.46)),
    (-114.864, 7.62, None),
    (INF, 5.05, None),
    (66.55, 2.96, (1.55027, 63.99)),
    (-56.974, 0.1, None),
    (34.901, 4.0, (1.70049, 55.71)),
    (-19.476, 1.2, (1.84666, 23.78)),
    (-63.227, 0.93, None),
    (60.865, 1.2, (1.883, 40.77)),
    (12.486, 24.89, None),
    (-25.0, 1.2, (1.48904, 70.07)),
    (40.0, 4.5, (1.85998, 28.2)),
    (-27.362, 13.13, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8873160B2/example-9")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == 14,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(D, is_primary=True)
lens.ray_tracer.set_aiming("robust")

y, u = lens.paraxial.marginal_ray()
out = {
    "f": value(lens.paraxial.f2()),
    "bf": -value(y[-2]) / value(u[-2]),
    "ih": abs(value(lens.trace_generic(0, 1, 0, 0, D).y)),
}
print(json.dumps(out))
