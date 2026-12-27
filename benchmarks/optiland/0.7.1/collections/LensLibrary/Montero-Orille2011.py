"""LensLibrary/Montero-Orille2011: Dyson spectrometer with a concave grating. Optiland 0.7.1.

The paraxial ray of Optiland takes the grating's deflection with it, so the focal length comes from
the same system with a plain mirror, and the rays are set up here from its entrance pupil.
"""

import json

import numpy as np
from optiland.materials import Material
from optiland.optic import Optic
from optiland.rays import RealRays

WAVES = (0.4, 0.7, 1.0, 1.35, 1.7)
OBJECT_Z = -62.298
BK7 = Material("BK7", "schott")


def build(grating):
    extra = {}
    if grating:
        extra = {
            "surface_type": "grating",
            "grating_order": 1,
            "grating_period": 1000 / 63.29,
            "groove_orientation_angle": 0.0,
            "interaction_type": "diffractive",
        }
    lens = Optic("LensLibrary/Montero-Orille2011")
    lens.surfaces.add(index=0, thickness=-OBJECT_Z, material=BK7)
    lens.surfaces.add(index=1, radius=-62.298, thickness=118.7, material="air")
    lens.surfaces.add(
        index=2, radius=-180.988, thickness=-118.7, material="mirror", is_stop=True, **extra
    )
    lens.surfaces.add(index=3, radius=-62.298, thickness=-62.28493462, material=BK7)
    lens.surfaces.add(index=4, material=BK7)  # the image lies in the glass
    lens.set_aperture("EPD", 1.0)
    lens.fields.set_type("object_height")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVES[0], is_primary=True)
    return lens


def value(x):
    return float(np.ravel(x)[0])


plain = build(False)
focal = abs(value(plain.paraxial.f2()))
pupil_radius = focal / 1.5 / 2
pupil_z = value(plain.paraxial.EPL())  # from surface 1, at z = 0

radius, turn = np.meshgrid(np.linspace(0, 1, 41), np.linspace(0, 2 * np.pi, 181))
px, py = (radius * np.cos(turn)).ravel(), (radius * np.sin(turn)).ravel()
direction = np.c_[pupil_radius * px, pupil_radius * py, np.full_like(px, pupil_z - OBJECT_Z)]
direction /= np.linalg.norm(direction, axis=1)[:, None]

lens = build(True)
largest = 0.0
for w in WAVES:
    zero, one = np.zeros_like(px), np.ones_like(px)
    rays = RealRays(zero, zero, OBJECT_Z * one, *direction.T, one, w * one)
    lens.surfaces.trace(rays)
    ok = np.ravel(rays.i) > 0
    largest = max(largest, np.nanmax(np.hypot(rays.x, rays.y)[ok]))

print(json.dumps({"zemax_ih": float(largest)}))
