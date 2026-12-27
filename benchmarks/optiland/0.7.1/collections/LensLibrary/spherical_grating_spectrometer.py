"""LensLibrary/spherical_grating_spectrometer: one concave spherical grating. Optiland 0.7.1.

The coordinate breaks only shift and tilt the image, so the surfaces get global positions.
"""

import json
import math

import numpy as np
from optiland.optic import Optic
from optiland.physical_apertures import RadialAperture
from optiland.rays import RealRays

WAVES = (0.45, 0.55, 0.65)
NA = 0.05
OBJECT_Z = -400.0

lens = Optic("LensLibrary/spherical_grating_spectrometer")
lens.surfaces.add(index=0, z=OBJECT_Z)
lens.surfaces.add(  # 2: grating, 400 lines/mm
    index=1, z=0.0, surface_type="grating", radius=-400.0, grating_order=1,
    grating_period=1000 / 400, groove_orientation_angle=0.0,
    interaction_type="diffractive", material="mirror",
    aperture=RadialAperture(30.0), is_stop=True,
)  # fmt: skip
lens.surfaces.add(  # 6: detector
    index=2, y=90.21016049, z=-400.0 + 10.67139078, rx=math.radians(12.70903299)
)

# cone of half angle asin(NA) about the z axis, filled evenly in the tangent
radius, turn = np.meshgrid(np.linspace(0, 1, 41), np.linspace(0, 2 * np.pi, 181))
slope = math.tan(math.asin(NA))
u, v = slope * (radius * np.cos(turn)).ravel(), slope * (radius * np.sin(turn)).ravel()
n = 1 / np.sqrt(1 + u**2 + v**2)

largest = 0.0
for w in WAVES:
    zero, one = np.zeros_like(u), np.ones_like(u)
    rays = RealRays(zero, zero, OBJECT_Z * one, u * n, v * n, n, one, w * one)
    lens.surfaces.trace(rays)
    lens.surfaces[-1].geometry.localize(rays)
    ok = np.ravel(rays.i) > 0
    largest = max(largest, np.nanmax(np.hypot(rays.x, rays.y)[ok]))

print(json.dumps({"zemax_ih": float(largest)}))
