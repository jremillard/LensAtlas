"""US7023622B2/table-1: three-element miniature microscope objective. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import IdealMaterial, Material
from optiland.optic import Optic

INF = np.inf
WAVE = 0.59
NA = 0.4
TOP = 0.12

BK7 = Material("N-BK7", "schott")
COC = IdealMaterial(1.5336176)

ROWS = [  # radius, thickness, material, K, A4, A6, A8
    (INF, 0.2, "air"),
    (-1.895, 1.004, COC),
    (-0.752, 0.05, "air", -0.226),
    (1.732, 1.938, COC, -2.568),
    (-1.646, 2.437, "air", 0.0, 2.32e-02, 2.57e-02, -8.7e-03),  # stop
    (-0.669, 1.0, COC),
    (-1.507, 2.414, "air", 1.01),
]


def value(x):
    return float(np.ravel(x)[0])


def array(x):
    return np.asarray(x, dtype=float).ravel()


def build(object_distance):
    lens = Optic("US7023622B2/table-1")
    lens.surfaces.add(index=0, thickness=object_distance, material=BK7)
    for i, (radius, thickness, material, *shape) in enumerate(ROWS, start=1):
        extra = {}
        if shape:
            conic, *terms = shape
            extra = {"conic": conic}
            if terms:
                extra |= {
                    "surface_type": "even_asphere",
                    "coefficients": [0.0, *terms],  # starts with r^2
                }
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, material=material,
            is_stop=i == 5, **extra,
        )  # fmt: skip
    lens.surfaces.add(index=len(ROWS) + 1)
    if np.isinf(object_distance):
        lens.set_aperture("EPD", 0.1)
        lens.fields.set_type("angle")
        lens.fields.add(y=0)
    else:
        lens.set_aperture("objectNA", NA)
        lens.fields.set_type("object_height")
        for height in (0, 0.06, TOP):
            lens.fields.add(y=height)
    lens.wavelengths.add(WAVE, is_primary=True)
    return lens


lens = build(0.15)
lens.ray_tracer.set_aiming("robust")


def spot(height):
    """RMS radius about the centroid in um, rays on a square grid over the pupil."""
    rays = lens.trace(0, height / TOP, WAVE, 101, "uniform")
    ok = array(rays.i) > 0
    x, y = array(rays.x)[ok], array(rays.y)[ok]
    return 1000 * np.sqrt(np.mean((x - x.mean()) ** 2 + (y - y.mean()) ** 2))


def largest():
    """Largest distance from the image center, over a polar grid on the whole pupil."""
    radius, turn = np.meshgrid(np.linspace(0, 1, 101), np.linspace(0, 2 * np.pi, 361))
    px, py = (radius * np.cos(turn)).ravel(), (radius * np.sin(turn)).ravel()
    out = 0.0
    for height in (0, 0.06, TOP):
        rays = lens.trace_generic(0, height / TOP, px, py, WAVE)
        out = max(out, np.nanmax(np.hypot(array(rays.x), array(rays.y))))
    return float(out)


far = build(INF)
y, u = far.paraxial.marginal_ray()
magnification = abs(value(lens.paraxial.magnification()))
out = {"magnification": magnification}
for label, height in (("0", 0), ("0p07", 0.07), ("0p1", 0.1), ("0p12", TOP)):
    out[f"spot_{label}"] = spot(height)
out["zemax_f"] = abs(value(far.paraxial.f2()))
out["zemax_bf"] = -value(y[-2]) / value(u[-2])
out["zemax_mag"] = magnification
out["zemax_ih"] = largest()
print(json.dumps(out))
