"""10.3390_mi15010064/table-1: three-element lens with a curved image. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.58756
HALF_FIELD = 32.0
ANGLES = (0, 5, 10, 15, 20, 25, 32)
IMAGE_RADIUS = -3.72562

N_FK51A = (1.48656, 84.468)
SF4 = (1.75620, 27.580)
P_SF8 = (1.68893, 31.250)

ROWS = [  # radius, thickness, glass, K, A (r^4), B, C, D (r^10)
    (0.60809, 0.32193, N_FK51A, -5.0530e-01, 1.5254e-01, 1.44297, -4.21545, 1.3683e01),
    (1.71796, 0.15826, None, 3.18955, 1.7895e-03, 1.2202e-01, -9.9545e-01, -5.2982e-01),
    (INF, 0.18291, None),
    (2.05032, 0.15, SF4, 2.70553, -6.4165e-01, -5.88438, 3.1152e01, -1.8758e02),
    (1.48313, 0.42407, None, 5.65199, -4.7730e-01, -1.51130, -2.27032, 2.8802e-01),
    (2.22951, 0.26284, P_SF8, -1.000e02, -5.7731e-01, 7.0377e-01, -2.1970e-01, -4.5454e-02),
    (1.50771, 0.5, None, -8.5819e01, -3.9086e-01, -5.8701e-02, 1.4844e-01, -7.1665e-02),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, stop, epd, angles, image_radius=INF):
    lens = Optic("10.3390_mi15010064/table-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        extra = {}
        if shape:
            conic, *terms = shape
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1, radius=image_radius)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    for angle in angles:
        lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


def focal_length(rows):
    return value(build(rows, 1, 0.01, (0,)).paraxial.f2())


lens = build(ROWS, 3, 0.7348, (0, HALF_FIELD), IMAGE_RADIUS)  # rays aim at the paraxial pupil


def trace(angle, px=0.0, py=0.0):
    """Position and direction at the image surface."""
    ray = lens.trace_generic(0, angle / HALF_FIELD, px, py, D)
    return (
        np.array([value(ray.x), value(ray.y), value(ray.z)]),
        np.array([value(ray.L), value(ray.M), value(ray.N)]),
    )


RIM = {"x": ((1, 0), (-1, 0)), "y": ((0, 1), (0, -1))}


def half_angle_sine(angle, axis):
    """Sine of half the angle between two opposite rim rays."""
    one, other = (trace(angle, *p)[1] for p in RIM[axis])
    return np.linalg.norm(one - other) / 2


def incidence(angle):
    """On the image, a sphere whose center is on the axis at its radius."""
    point, direction = trace(angle)
    center = np.array([0, 0, sum(row[1] for row in ROWS) + IMAGE_RADIUS])
    normal = (point - center) / abs(IMAGE_RADIUS)
    return np.degrees(np.arccos(abs(normal @ direction)))


focal = value(lens.paraxial.f2())
y, u = build(ROWS, 3, 0.01, (0,)).paraxial.marginal_ray()
back_focus = -value(y[-2]) / value(u[-2])

landing = [trace(HALF_FIELD, *p)[0] for p in ((0, 0), *RIM["x"], *RIM["y"])]
out = {
    "f": focal,
    "ih": focal * np.tan(np.radians(HALF_FIELD)),
    "edge": max(np.hypot(p[0], p[1]) for p in landing),
    "k1": 1 / focal_length(ROWS[0:2]),
    "k2": 1 / focal_length(ROWS[3:5]),
    "k3": 1 / focal_length(ROWS[5:7]),
    "k12": 1 / focal_length(ROWS[0:5]),
    "delta": back_focus - focal,
}
for angle in ANGLES:
    if angle:
        out[f"inc{angle}"] = incidence(angle)
    out[f"nax{angle}"] = half_angle_sine(angle, "x")
    out[f"nay{angle}"] = half_angle_sine(angle, "y")
print(json.dumps(out))
