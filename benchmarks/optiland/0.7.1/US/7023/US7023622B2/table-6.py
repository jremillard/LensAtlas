"""US7023622B2/table-6: four-element miniature microscope objective, PPNN. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVE = 0.55
NA = 0.6
TOP = 0.11

BK7 = IdealMaterial(1.5185224)
COC = IdealMaterial(1.5357263)
POLYSTYR = IdealMaterial(1.5945306)

ROWS = [  # radius, thickness, material, K, A4, A6, A8
    (INF, 0.15, "air"),
    (-23.26136, 0.9217052, COC),
    (-0.6276505, 0.2880671, "air", -0.888),
    (4.496001, 1.171553, COC, 8.129),
    (-1.129526, 0.0561837, "air", -5.95),
    (-2.864257, 1.536427, POLYSTYR, 0.0, 4.1e-01, -2.1e-01, 3.1e-02),  # stop
    (-9.683873, 0.9455018, "air", -209.664),
    (1.743356, 2.240533, COC, 0.0, -1.9e-01, -1.1e-01, -9.9e-02),
    (0.5305556, 1.417645, "air", -2.247),
]


def value(x):
    return float(np.ravel(x)[0])


def array(x):
    return np.asarray(x, dtype=float).ravel()


def build(object_distance):
    lens = Optic("US7023622B2/table-6")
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
out = {"zemax_f": abs(value(far.paraxial.f2()))}
out["zemax_bf"] = -value(y[-2]) / value(u[-2])
out["zemax_mag"] = abs(value(lens.paraxial.magnification()))
out["zemax_ih"] = largest()
print(json.dumps(out))
