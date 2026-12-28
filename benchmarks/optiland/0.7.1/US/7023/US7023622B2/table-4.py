"""US7023622B2/table-4: four-element miniature microscope objective. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import IdealMaterial, Material
from optiland.optic import Optic

INF = np.inf
WAVE = 0.59
NA = 0.6
TOP = 0.12

BK7 = Material("N-BK7", "schott")
COC = IdealMaterial(1.5336176)
POLYSTYR = IdealMaterial(1.5902476)

ROWS = [  # radius, thickness, material, K, A4, A6, A8
    (INF, 0.15, "air"),
    (INF, 1.0, COC),
    (-0.61, 0.05, "air", -0.647),
    (2.08, 1.2, COC, -2.467),
    (-1.43, 0.05, "air", -2.84),
    (-3.21, 1.49, POLYSTYR, 0.0, 3.21e-01, -2e-01, 7.3e-02),  # stop
    (2.19, 1.3, "air", 6.86),
    (1.16, 2.3, COC, 0.0, -1.55e-01, -3.8e-02, 0.0),
    (0.64, 1.494649, "air", -1.87),
]


def value(x):
    return float(np.ravel(x)[0])


def array(x):
    return np.asarray(x, dtype=float).ravel()


def build(object_distance):
    lens = Optic("US7023622B2/table-4")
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
            is_stop=i == 6, **extra,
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


lens = build(0.15)  # the rays fill the paraxial entrance pupil, as in the Zemax report
aimed = build(0.15)
aimed.ray_tracer.set_aiming("robust")


def spot(height):
    """RMS radius about the centroid in um, rays on a square grid over the pupil."""
    rays = aimed.trace(0, height / TOP, WAVE, 101, "uniform")
    ok = array(rays.i) > 0
    x, y = array(rays.x)[ok], array(rays.y)[ok]
    return 1000 * np.sqrt(np.mean((x - x.mean()) ** 2 + (y - y.mean()) ** 2))


def magnification_at_image():
    """Height of the chief ray of a small object height in the given image plane."""
    small = 1e-3
    return abs(value(lens.trace_generic(0, small / TOP, 0, 0, WAVE).y)) / small


def largest():
    """Largest distance from the image center of the top and bottom edge rays."""
    px, py = np.zeros(2), np.array([1.0, -1.0])
    out = 0.0
    for height in (0, 0.06, TOP):
        rays = lens.trace_generic(0, height / TOP, px, py, WAVE)
        out = max(out, np.nanmax(np.hypot(array(rays.x), array(rays.y))))
    return float(out)


far = build(INF)
y, u = far.paraxial.marginal_ray()
out = {"magnification": magnification_at_image()}
for label, height in (("0", 0), ("0p07", 0.07), ("0p1", 0.1), ("0p12", TOP)):
    out[f"spot_{label}"] = spot(height)
out["zemax_f"] = abs(value(far.paraxial.f2()))
out["zemax_bf"] = -value(y[-2]) / value(u[-2])
out["zemax_mag"] = abs(value(lens.paraxial.magnification()))
out["zemax_ih"] = largest()
print(json.dumps(out))
