"""US7023622B2/table-7: four-element miniature microscope objective of NA 0.9, PPNP. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVE = 0.62
NA = 0.9
TOP = 0.11

BK7 = IdealMaterial(1.5155395)
LAK10 = IdealMaterial(1.7177924)
COC = IdealMaterial(1.5323209)
POLYSTYR = IdealMaterial(1.5876183)

ROWS = [  # radius, thickness, material, K, A4, A6, A8
    (INF, 0.1, "air"),
    (INF, 1.0, LAK10),
    (-0.728, 0.05, "air", -0.729),
    (2.538, 1.1175, LAK10, -2.669),
    (-1.999, 0.05, "air", -5.409),
    (-2.527, 1.7237, POLYSTYR, 0.0, 3.42e-01, -2.04e-01, 5.3e-02),  # stop
    (2.936, 0.713, "air", 12.886),
    (1.105, 2.5704, COC, 0.0, -1.75e-01, -5.5e-02, 0.0),
    (0.72, 1.4759, "air", -1.92),
]


def value(x):
    return float(np.ravel(x)[0])


def array(x):
    return np.asarray(x, dtype=float).ravel()


def build(object_distance):
    lens = Optic("US7023622B2/table-7")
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
        for height in (0, 0.055, TOP):
            lens.fields.add(y=height)
    lens.wavelengths.add(WAVE, is_primary=True)
    return lens


lens = build(0.15)  # the rays fill the paraxial entrance pupil, as in the Zemax report


def magnification_at_image():
    """Height of the chief ray of a small object height in the given image plane."""
    small = 1e-3
    return abs(value(lens.trace_generic(0, small / TOP, 0, 0, WAVE).y)) / small


def largest():
    """Largest distance from the image center of the top and bottom edge rays."""
    px, py = np.zeros(2), np.array([1.0, -1.0])
    out = 0.0
    for height in (0, 0.055, TOP):
        rays = lens.trace_generic(0, height / TOP, px, py, WAVE)
        out = max(out, np.nanmax(np.hypot(array(rays.x), array(rays.y))))
    return float(out)


far = build(INF)
y, u = far.paraxial.marginal_ray()
out = {"magnification": magnification_at_image()}
out["zemax_f"] = abs(value(far.paraxial.f2()))
out["zemax_bf"] = -value(y[-2]) / value(u[-2])
out["zemax_mag"] = abs(value(lens.paraxial.magnification()))
out["zemax_ih"] = largest()
print(json.dumps(out))
