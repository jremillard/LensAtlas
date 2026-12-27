"""US5000548A/library-a: four-element microscope objective, NA 0.25. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import Material
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
OBJECT = 12.893
FIELDS = (0, 0.5)  # object heights

LAC7 = Material("LAC7", "hoya")
CAF2 = Material("CaF2", "Malitson")

ROWS = [  # radius, thickness, material
    (15.387, 1.106, LAC7),
    (7.278, 0.131, "air"),
    (7.596, 2.902, CAF2),
    (-8.722, 6.693, "air"),
    (407.06, 1.091, LAC7),
    (9.338, 0.1, "air"),  # stop
    (8.876, 3.025, CAF2),
    (-14.249, 170, "air"),
]


def value(x):
    return float(np.ravel(x)[0])


def build(object_distance):
    lens = Optic("US5000548A/library-a")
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
    """Largest distance from the image center, over a polar grid on the whole pupil."""
    radius, turn = np.meshgrid(np.linspace(0, 1, 101), np.linspace(0, 2 * np.pi, 361))
    px, py = (radius * np.cos(turn)).ravel(), (radius * np.sin(turn)).ravel()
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
    "zemax_f": abs(value(far.paraxial.f2())),
    "zemax_bf": -value(y_far[-2]) / value(u_far[-2]),
    "zemax_mag": abs(value(lens.paraxial.magnification())),
    "zemax_ih": largest(),
}
print(json.dumps(out))
