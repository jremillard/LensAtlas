"""LensLibrary/Yang2016a: fisheye lens of 180 degrees for 35 mm cameras, f/2.84. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
# Optiland rejects a field of exactly 90 deg (singular tangent): 1e-4 deg short of it
EDGE = 89.9999
ANGLES = (0.0, 30.0, 60.0, EDGE)

ROWS = [  # radius, thickness, (index, Abbe number)
    (81, 5, None),
    (76.461, 3, (1.6968, 55.4)),
    (20.615, 16.324, None),
    (-144.269, 2.5, (1.6968, 55.4)),
    (19.579, 10.993, None),
    (168.743, 4, (1.51112, 60.4)),
    (-118.106, 0, None),
    (26.797, 4, (1.5168, 64.2)),
    (35.702, 5, (1.64769, 33.8)),
    (-198.347, 15.645, None),
    (INF, 3.575, None),  # stop
    (83.789, 4.715, (1.497, 81.6)),
    (-13.597, 1.5, (1.80518, 25.4)),
    (-30.051, 0, None),
    (123.727, 4, (1.5168, 64.2)),
    (-52.823, 38.25244528, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("LensLibrary/Yang2016a")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, is_stop=i == 11,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
    )  # fmt: skip
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("imageFNO", 2.84)
lens.fields.set_type("angle")
for angle in ANGLES:
    lens.fields.add(y=angle)
for wave in WAVES:
    lens.wavelengths.add(wave, is_primary=wave == WAVES[1])
lens.ray_tracer.set_aiming("robust")


def heights(angle, wave, py):
    """Heights in the image plane of the rays at the pupil heights `py`."""
    rays = lens.trace_generic(0, angle / EDGE, np.zeros(len(py)), np.array(py), wave)
    return np.where(np.ravel(rays.i) > 0, np.ravel(rays.y), np.nan)


largest = max(np.nanmax(np.abs(heights(a, w, [1.0, -1.0]))) for a in ANGLES for w in WAVES)
lateral = max(np.ptp([heights(a, w, [0.0])[0] for w in WAVES]) for a in ANGLES)

y, u = lens.paraxial.marginal_ray()
f = value(lens.paraxial.f2())
bf = -value(y[-2]) / value(u[-2])
out = {
    "f": f,
    "bf": bf,
    "ih": abs(float(heights(EDGE, WAVES[1], [0.0])[0])),
    "lateral": 1000 * float(lateral),
    "zemax_f": abs(f),
    "zemax_bf": bf,
    "zemax_ih": float(largest),
}
print(json.dumps(out))
