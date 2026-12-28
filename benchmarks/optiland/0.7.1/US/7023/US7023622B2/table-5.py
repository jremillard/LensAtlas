"""US7023622B2/table-5: four-element miniature microscope objective, PPPN, all polystyrene. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVE = 0.55
NA = 0.6
TOP = 0.16

BK7 = IdealMaterial(1.5185224)
POLYSTYR = IdealMaterial(1.5945306)

ROWS = [  # radius, thickness, material, K, A2, A4, A6, A8
    (INF, 0.2, "air"),
    (-5.506, 1.1, POLYSTYR, -1159.02),
    (-1.0, 0.1, "air", -0.32),
    (INF, 1.2, POLYSTYR, 0.0, 3.48e-01, -5.2e-02, 2e-02, 0.0),
    (INF, 0.271, "air", 0.0, -2.09e-01, -1.1e-02, 2.2e-02, 0.0),
    (-1.275, 2.784, POLYSTYR, -4.69),  # stop
    (-1.601, 0.1, "air", -5.26),
    (INF, 0.748, POLYSTYR, 0.0, 4.55e-01, -7.1e-02, -1.82e-01, 9e-03),
    (INF, 4.969, "air", 0.0, 8.48e-01, -7.47e-01, 2.33e-01, 0.0),
]


def value(x):
    return float(np.ravel(x)[0])


def array(x):
    return np.asarray(x, dtype=float).ravel()


def build(object_distance):
    lens = Optic("US7023622B2/table-5")
    lens.surfaces.add(index=0, thickness=object_distance, material=BK7)
    for i, (radius, thickness, material, *shape) in enumerate(ROWS, start=1):
        extra = {}
        if shape:
            conic, *terms = shape
            extra = {"conic": conic}
            if terms:
                extra |= {
                    "surface_type": "even_asphere",
                    "coefficients": terms,  # starts with r^2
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
        for height in (0, 0.08, TOP):
            lens.fields.add(y=height)
    lens.wavelengths.add(WAVE, is_primary=True)
    return lens


lens = build(0.15)  # the rays fill the paraxial entrance pupil, as in the Zemax report


def largest():
    """Largest distance from the image center of the top and bottom edge rays."""
    px, py = np.zeros(2), np.array([1.0, -1.0])
    out = 0.0
    for height in (0, 0.08, TOP):
        rays = lens.trace_generic(0, height / TOP, px, py, WAVE)
        out = max(out, np.nanmax(np.hypot(array(rays.x), array(rays.y))))
    return float(out)


far = build(INF)
y, u = far.paraxial.marginal_ray()
out = {"zemax_f": abs(value(far.paraxial.f2()))}
out["zemax_bf"] = -value(y[-2]) / value(u[-2])
out["zemax_mag"] = abs(value(lens.paraxial.magnification()))
out["zemax_ih"] = largest()
print(json.dumps(out))
