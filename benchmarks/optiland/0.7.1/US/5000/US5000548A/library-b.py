"""US5000548A/library-b: four-element microscope objective, NA 0.25. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import Material
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
OBJECT = 8.489
FIELDS = (0, 0.2, 0.4)  # object heights

LAC7 = Material("LAC7", "hoya")
CAF2 = Material("CaF2", "Malitson")

ROWS = [  # radius, thickness, material
    (14.783, 1.287, LAC7),
    (5.761, 0.05, "air"),
    (5.842, 3.122, CAF2),
    (-6.772, 17.329, "air"),
    (701.163, 1.306, LAC7),
    (10.413, 0.05, "air"),  # stop
    (9.934, 3.225, CAF2),
    (-11.648, 170, "air"),
]


def value(x):
    return float(np.ravel(x)[0])


def build(object_distance):
    lens = Optic("US5000548A/library-b")
    lens.surfaces.add(index=0, thickness=object_distance)
    for i, (radius, thickness, material) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, material=material,
            is_stop=i == 6,
        )  # fmt: skip
    lens.surfaces.add(index=len(ROWS) + 1)
    if np.isinf(object_distance):
        lens.set_aperture("EPD", 1.0)
        lens.fields.set_type("angle")
        lens.fields.add(y=0)
    else:
        lens.set_aperture("objectNA", 0.25)
        lens.fields.set_type("object_height")
        for height in FIELDS:
            lens.fields.add(y=height)
    for wave in WAVES:
        lens.wavelengths.add(wave, is_primary=wave == WAVES[1])
    return lens


def largest():
    """Largest distance from the image center of the top and bottom edge rays."""
    px, py = np.zeros(2), np.array([1.0, -1.0])
    out = 0.0
    for height in FIELDS:
        for wave in WAVES:
            rays = lens.trace_generic(0, height / FIELDS[-1], px, py, wave)
            out = max(out, np.nanmax(np.hypot(np.ravel(rays.x), np.ravel(rays.y))))
    return float(out)


lens = build(OBJECT)
far = build(INF)
y, u = lens.paraxial.marginal_ray()
y_far, u_far = far.paraxial.marginal_ray()
out = {
    "bf": -value(y[-2]) / value(u[-2]),
    "f": value(far.paraxial.f2()),
    "zemax_f": abs(value(far.paraxial.f2())),
    "zemax_bf": -value(y_far[-2]) / value(u_far[-2]),
    "zemax_mag": abs(value(lens.paraxial.magnification())),
    "zemax_ih": largest(),
}
print(json.dumps(out))
