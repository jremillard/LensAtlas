"""US4265510A/system-30: off-axis telescope with three conic mirrors. Optiland 0.7.1.

The coordinate breaks are turned into global vertex positions. The stop is the first surface,
so the parallel rays are set up there and need no aiming.
"""

import json
import math

import numpy as np
from optiland.optic import Optic
from optiland.rays import RealRays

INF = np.inf
WAVE = 10.0
EPD = 32.4
FIELDS = [(0, -2.5), (0, -2.25), (0, -2.75), (5, -2.5), (5, -2.25), (5, -2.75)]  # deg, x and y

# radius, K, vertex y, vertex z, tilt about x (deg, same sense as the table)
MIRRORS = [
    (-112.58, -0.7762, 31.6, 80.19, 0.0),
    (-33.574, -3.4876, 32.297, 80.19 - 49.222, -2.2521),
    (-46.402, -0.18303, 33.537, 80.19 - 49.222 + 58.603, -2.0983),
]
IMAGE_Z = 80.19 - 49.222 + 58.603 - 46.703  # flat, not tilted


def array(x):
    return np.asarray(x, dtype=float).ravel()


lens = Optic("US4265510A/system-30")
lens.surfaces.add(index=0, z=-INF)
lens.surfaces.add(index=1, z=0.0, is_stop=True)
for i, (radius, conic, y, z, tilt) in enumerate(MIRRORS, start=2):
    lens.surfaces.add(
        index=i, radius=radius, conic=conic, y=y, z=z, rx=math.radians(tilt), material="mirror"
    )
lens.surfaces.add(index=5, z=IMAGE_Z)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVE, is_primary=True)

TAN_X = 1e-4


def chief_x(tan_x):
    """Image position in x of the ray through the center of the stop, y field -2.5 deg."""
    tan_y = math.tan(math.radians(-2.5))
    norm = math.sqrt(1 + tan_x**2 + tan_y**2)
    start = -10.0
    rays = RealRays(
        start * tan_x, start * tan_y, start, tan_x / norm, tan_y / norm, 1 / norm, 1.0, WAVE
    )
    lens.surfaces.trace(rays)
    return float(array(rays.x)[0])


focal = abs(chief_x(TAN_X) - chief_x(-TAN_X)) / (2 * TAN_X)

# Square grid over the round pupil.
step = np.linspace(-1, 1, 81)
px, py = (t.ravel() for t in np.meshgrid(step, step))
inside = np.hypot(px, py) <= 1
px, py = px[inside] * EPD / 2, py[inside] * EPD / 2


def diameter(field):
    """Diameter about the centroid with 80% of the rays, at the image plane."""
    tx, ty = (math.tan(math.radians(a)) for a in field)
    norm = math.sqrt(1 + tx**2 + ty**2)
    start = -10.0
    one = np.ones_like(px)
    rays = RealRays(
        px + start * tx, py + start * ty, start * one,
        one * tx / norm, one * ty / norm, one / norm, one, WAVE * one,
    )  # fmt: skip
    lens.surfaces.trace(rays)
    x, y = array(rays.x), array(rays.y)
    return 2 * np.quantile(np.hypot(x - x.mean(), y - y.mean()), 0.8)


print(json.dumps({"f": focal, "d80": 1e6 * max(diameter(f) for f in FIELDS) / focal}))
