"""LensLibrary/double_amici_spect: direct-vision spectrometer with a double Amici prism. Optiland 0.7.1."""

import json
import math

import numpy as np
from optiland.materials import DataMaterial, Material
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4, 0.5, 0.7)
FIELDS = [(0.0, 0.0), (-7.64, 3.0), (7.64, -3.0), (0.0, -7.64), (0.0, 7.64)]

BK7 = Material("BK7", "schott")
SF57 = Material("N-SF57", "schott")
SF10 = Material("SF10", "schott")
# not in the package: indices of lens.md
BAFN10 = DataMaterial.from_samples(WAVES, [1.6960504, 1.6782523, 1.6636895], name="BAFN10")

ROWS = [  # radius, thickness, material, slope of a tilted plane (z = slope * y)
    (INF, 16.0, "air", 0.0),
    (INF, 18.48, BK7, 0.3153),
    (INF, 9.24, SF57, -0.4557),
    (INF, 9.24, SF57, 0.0),
    (INF, 18.48, BK7, 0.4557),
    (INF, 47.62030473, "air", -0.3153),
    (604.72, 8.24, SF10, 0.0),  # stop
    (69.04, 12.88, BAFN10, 0.0),
    (-112.88, 155.3984816, "air", 0.0),
]


def build():
    lens = Optic("LensLibrary/double_amici_spect")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, material, slope) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, material=material,
            rx=math.atan(slope), is_stop=i == 7,
        )  # fmt: skip
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", 20.0)
    lens.fields.set_type("angle")
    for x, y in FIELDS:
        lens.fields.add(x=x, y=y)
    for w in WAVES:
        lens.wavelengths.add(w, is_primary=w == WAVES[1])
    return lens


def value(x):
    return float(np.ravel(x)[0])


lens = build()
focal = abs(value(lens.paraxial.f2()))
y, u = lens.paraxial.marginal_ray()
px, py = np.zeros(2), np.array([1.0, -1.0])  # top and bottom edge rays
largest = 0.0
biggest = max(math.hypot(*field) for field in FIELDS)
for x_angle, y_angle in FIELDS:
    for w in WAVES:
        rays = lens.trace_generic(x_angle / biggest, y_angle / biggest, px, py, w)
        ok = np.ravel(rays.i) > 0
        largest = max(largest, np.nanmax(np.hypot(rays.x, rays.y)[ok]))

print(json.dumps({
    "zemax_f": focal,
    "zemax_bf": -value(y[-2]) / value(u[-2]),
    "zemax_ih": float(largest),
}))
