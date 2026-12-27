"""LensLibrary/toroidal_grating_spectrometer: one concave toroidal grating. Optiland 0.7.1.

Optiland's grating geometry is spherical or conic only, so the toroid is a toroidal surface with a
linear grating phase profile. The coordinate breaks only shift and tilt the image.
"""

import json
import math

import numpy as np
from optiland.optic import Optic
from optiland.phase.linear_grating import LinearGratingPhaseProfile
from optiland.physical_apertures import RadialAperture
from optiland.rays import RealRays

WAVES = (0.45, 0.55, 0.65)
NA = 0.05
OBJECT_Z = -400.0

lens = Optic("LensLibrary/toroidal_grating_spectrometer")
lens.surfaces.add(index=0, z=OBJECT_Z)
lens.surfaces.add(  # 2: toroidal grating, 400 lines/mm, spaced along y
    index=1, z=0.0, surface_type="toroidal", radius=-400.0, radius_y=-400.0,
    radius_x=-389.9765716, toroidal_coeffs_poly_y=[], material="mirror",
    phase_profile=LinearGratingPhaseProfile(period=1 / 400, angle=math.pi / 2, order=1),
    aperture=RadialAperture(30.0), is_stop=True,
)  # fmt: skip
lens.surfaces.add(  # 6: detector
    index=2, y=90.21016049, z=-400.0 + 20.8025012, rx=math.radians(12.70903299)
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
