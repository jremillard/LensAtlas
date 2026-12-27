"""LensLibrary/Dyson1959: unit-magnification Dyson relay, f/0.5. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import Material
from optiland.optic import Optic

INF = np.inf
WAVE = 0.253
FIELDS = (0.0, 2.0, 4.0)
silica = Material("fused silica")


def build(epd):
    lens = Optic("LensLibrary/Dyson1959")
    lens.surfaces.add(index=0, thickness=35.9, material=silica)
    lens.surfaces.add(index=1, radius=-35.92906, thickness=64.1, material="air")
    lens.surfaces.add(index=2, radius=-100.0, thickness=-64.1, material="mirror", is_stop=True)
    lens.surfaces.add(index=3, radius=-35.92906, thickness=-35.91951355, material=silica)
    lens.surfaces.add(index=4, material=silica)  # the image lies in the silica
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("object_height")
    for height in FIELDS:
        lens.fields.add(y=height)
    lens.wavelengths.add(WAVE, is_primary=True)
    return lens


def value(x):
    return float(np.ravel(x)[0])


focal = abs(value(build(1.0).paraxial.f2()))
lens = build(focal / 0.5)
_, u = lens.paraxial.marginal_ray()

px, py = np.zeros(2), np.array([1.0, -1.0])  # top and bottom edge rays
largest = 0.0
for height in FIELDS:
    rays = lens.trace_generic(0, height / FIELDS[-1], px, py, WAVE)
    ok = np.ravel(rays.i) > 0
    largest = max(largest, np.nanmax(np.hypot(rays.x, rays.y)[ok]))

print(json.dumps({
    "zemax_mag": abs(value(u[0]) / value(u[-2])),
    "zemax_ih": float(largest),
}))
