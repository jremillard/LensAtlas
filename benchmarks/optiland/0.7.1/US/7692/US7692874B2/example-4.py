"""US7692874B2/example-4: miniature camera lens, 3 elements, 3.77 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.77 / 2.8
HALF_FIELD = 36.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.1, None),  # 1: stop
    (3.076, 1.11, (1.53071, 55.69)),
    (-1.651, 0.42, None),
    (-0.838, 0.8, (1.63259, 23.27)),
    (-1.568, 0.4, None),  # 5
    (3.271, 1.39, (1.53071, 55.69)),
    (2.771, 0.74, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.561, -4.45188e-02, -2.78685e-02, -4.80497e-02, 0.0),
    3: (-1.11, -7.35754e-02, -2.18139e-03, 8.64574e-03, -1.50468e-02),
    4: (-0.906, 1.4087e-01, 1.10717e-01, -7.36659e-02, 1.76769e-02),
    5: (-0.424, 6.85954e-02, 5.20628e-02, -1.17039e-02, 1.12392e-03),
    6: (-15.009, -1.96223e-02, -7.6026e-03, 3.02406e-03, -7.56075e-04),
    7: (-2.04, -4.50247e-02, 6.82918e-03, -1.05009e-03, 3.98509e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7692874B2/example-4")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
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
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
# From surface 7, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[6:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
