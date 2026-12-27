"""US5880879A/table-1: 3 to 5 um objective with a diffractive surface. Optiland 0.7.1."""

import json
import math

import numpy as np
from optiland.materials import DataMaterial
from optiland.optic import Optic
from optiland.phase import RadialPhaseProfile
from optiland.rays import RealRays

INF = np.inf
WAVE = 4.0
HALF_FIELD = 11.13

GERMANIUM = DataMaterial.from_samples([3.0, 4.0, 5.0], [4.044681, 4.024721, 4.015778], name="Ge")
SILICON = DataMaterial.from_samples([3.0, 4.0, 5.0], [3.432322, 3.425300, 3.422067], name="Si")

ASPHERE = [0.0, 4.84182e-07, 1.65762e-10, 5.06262e-13]  # starts with r^2
PATH_MM = [-3.3364e-04, 2.2959e-07, 9.4152e-10, -8.7409e-12, 1.4345e-14]
PHASE = RadialPhaseProfile([2 * math.pi / (WAVE * 1e-3) * c for c in PATH_MM])


def value(x):
    return float(np.ravel(x)[0])


def build():
    rows = [
        (46.694, 4.0, GERMANIUM, {}),
        (1 / 0.02180425, 32.4129, "air", {"surface_type": "even_asphere", "coefficients": ASPHERE}),
        (INF, 9.7375, "air", {}),
        (130.850, 6.0, GERMANIUM, {}),
        (INF, 10.9476, "air", {"interaction_type": "phase", "phase_profile": PHASE}),
        (INF, 3.0, SILICON, {}),
        (INF, 23.0, "air", {}),
    ]
    lens = Optic("US5880879A/table-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, material, extra) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, material=material,
            is_stop=i == 3, **extra,
        )  # fmt: skip
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", 20.0)
    lens.fields.set_type("angle")
    for angle in (0, HALF_FIELD):
        lens.fields.add(y=angle)
    for w in (WAVE, 3.0, 5.0):
        lens.wavelengths.add(w, is_primary=w == WAVE)
    lens.ray_tracer.set_aiming("robust")
    return lens


lens = build()


def near_axis(wavelength, y=1e-3):
    """Focal length and focus from the image plane, from a ray close to the axis."""
    one = np.ones(1)
    rays = RealRays(0 * one, y * one, -10 * one, 0 * one, 0 * one, one, one, wavelength * one)
    lens.surfaces.trace(rays)
    slope = value(rays.M) / value(rays.N)
    return -y / slope, -value(rays.y) / slope


focal, focus4 = near_axis(WAVE)


def distortion(fraction):
    """``fraction`` is that of the paraxial image height."""
    tangent = fraction * math.tan(math.radians(HALF_FIELD))
    angle = math.degrees(math.atan(tangent))
    height = abs(value(lens.trace_generic(0, angle / HALF_FIELD, 0, 0, WAVE).y))
    return 100 * (height / (focal * tangent) - 1)


def field_focus(px, py, position, direction):
    """Focus of two rays close to the chief ray at the edge of the field."""
    a = lens.trace_generic(0, 1, px, py, WAVE)
    x1, u1 = value(getattr(a, position)), value(getattr(a, direction)) / value(a.N)
    b = lens.trace_generic(0, 1, -px, -py, WAVE)
    x2, u2 = value(getattr(b, position)), value(getattr(b, direction)) / value(b.N)
    return -(x1 - x2) / (u1 - u2)


print(json.dumps({
    "ih": focal * math.tan(math.radians(HALF_FIELD)),
    "dist100": distortion(1.0),
    "dist75": distortion(0.75),
    "dist50": distortion(0.5),
    "fc_x": field_focus(1e-3, 0, "x", "L"),
    "fc_y": field_focus(0, 1e-3, "y", "M"),
    "focus3": near_axis(3.0)[1],
    "focus4": focus4,
    "focus5": near_axis(5.0)[1],
}))
