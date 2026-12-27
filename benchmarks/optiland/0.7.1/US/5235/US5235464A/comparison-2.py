"""US5235464A/comparison-2: two gradient-index meniscus lenses, f/1.8. Optiland 0.7.1.

Optiland's gradient material has no dispersion, so there is one model for each wavelength.
Its rays have to start in front of the first gradient lens, so the pupil is handled here: the
rays are launched from a plane in front of the lens, and the chief ray is aimed at the stop.
"""

import json
import math

import numpy as np
from optiland.materials import GradientMaterial
from optiland.optic import Optic
from optiland.rays import RealRays
from scipy.optimize import brentq

INF = np.inf
LINES = {"d": 0.5875618, "C": 0.6562725, "F": 0.4861327}
EPD = 50.0 / 1.8
HALF_FIELD = 23.4

GRADIENT_A = {  # N0 to N3
    "d": (1.72151, -0.12526e-02, 0.10905e-05, -0.43448e-09),
    "C": (1.71436, -0.12317e-02, 0.10905e-05, -0.43448e-09),
    "F": (1.73904, -0.13013e-02, 0.10905e-05, -0.43448e-09),
}
GRADIENT_B = {
    "d": (1.72151, -0.81124e-03, 0.43705e-07, 0.40694e-10),
    "C": (1.71436, -0.79772e-03, 0.43705e-07, 0.40694e-10),
    "F": (1.73904, -0.84279e-03, 0.43705e-07, 0.40694e-10),
}


def value(x):
    return float(np.ravel(x)[0])


def build(line, back=0.0):
    lens = Optic("US5235464A/comparison-2")
    rows = [
        (75.1095, 10.6560, GradientMaterial(*GRADIENT_A[line])),
        (25.0620, 3.6000, "air"),
        (INF, 7.0298, "air"),
        (-41.0685, 9.4642, GradientMaterial(*GRADIENT_B[line])),
        (-45.7069, back, "air"),
    ]
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, material) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, material=material, is_stop=i == 3
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(LINES[line], is_primary=True)
    return lens


def trace(lens, y, angle, line):
    """One ray in the YZ plane, starting 20 mm in front of the lens."""
    one = np.ones(1)
    a = math.radians(angle)
    rays = RealRays(0 * one, y * one, -20 * one, 0 * one, math.sin(a) * one, math.cos(a) * one,
                    one, LINES[line] * one)  # fmt: skip
    lens.surfaces.trace(rays)
    return rays


def focus(line, y):
    """Focal length and distance of the focus from the last vertex, for a parallel ray."""
    rays = trace(build(line), y, 0.0, line)
    slope = value(rays.M) / value(rays.N)
    return -y / slope, -value(rays.y) / slope


focal, back = focus("d", 0.01)
lens = build("d", back)


def height_at_stop(y):
    trace(lens, y, HALF_FIELD, "d")
    return value(np.asarray(lens.surfaces.y)[3])


start = brentq(height_at_stop, -30, 0)
chief = trace(lens, start, HALF_FIELD, "d")
print(json.dumps({
    "f": focal,
    "ih": abs(value(chief.y)),
    "focus_F": focus("F", 0.01)[1] - back,
    "focus_C": focus("C", 0.01)[1] - back,
    "edge_F": focus("F", EPD / 2)[1] - back,
    "edge_C": focus("C", EPD / 2)[1] - back,
    "edge_d": focus("d", EPD / 2)[1] - back,
}))
