"""US10678020B2/example-4: miniature camera lens, 6 elements, 4.96 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.96 / 2.3
HALF_FIELD = 18.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.5026, 0.8904, (1.544, 55.86)),  # 1
    (-5.9651, 0.04, None),
    (13.1676, 0.207, (1.661, 20.37)),  # 3: stop
    (2.4683, 0.2851, None),
    (13.726, 0.2871, (1.535, 55.66)),  # 5
    (7.8046, 0.6531, None),
    (-2.8775, 0.2, (1.544, 55.86)),
    (-180.0, 0.3454, None),
    (13.7361, 0.3461, (1.661, 20.37)),
    (-8.9841, 0.2541, None),  # 10
    (-6.9943, 0.27, (1.535, 55.66)),
    (10.472, 0.3, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.4224, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.243291, 3.345436e-02, 5.136438e-03, -1.703369e-02, 2.449009e-02, -2.138486e-02, 8.283905e-03, -9.368945e-04),
    2: (-0.3981458, 4.51947e-03, 1.783724e-01, -4.465511e-01, 6.080996e-01, -4.932983e-01, 2.247687e-01, -4.398784e-02),
    3: (0.0, 2.031833e-02, 2.461385e-01, -4.871715e-01, 4.931178e-01, -2.17169e-01, -7.276611e-03, 2.936294e-02),
    4: (1.893028, 8.205959e-02, 1.603189e-01, -1.239849e-01, 3.160078e-02, 1.811286e-01, -2.992564e-01, 2.716118e-01),
    5: (0.0, 9.591659e-02, 4.55777e-02, 1.255128e-02, -1.049472e-01, 9.766178e-02, 0.0, 0.0),
    6: (0.0, -3.369562e-02, 3.448572e-03, -1.036999e-01, 9.011875e-03, -3.48856e-02, 0.0, 0.0),
    7: (9.437693, -4.696156e-01, 5.09743e-01, -1.886331e-01, -1.342362e-01, -2.091269e-01, 0.0, 0.0),
    8: (98.99756, -4.755401e-01, 6.197621e-01, -1.257407e-01, -1.654253e-01, 5.867473e-02, 0.0, 0.0),
    9: (0.0, -1.331935e-01, -3.399897e-01, 8.014409e-01, -9.40533e-01, 6.207794e-01, -1.689167e-01, 0.0),
    10: (46.29869, -5.744238e-02, -3.004777e-01, 4.83985e-01, -3.990654e-01, 1.894554e-01, -3.687053e-02, 0.0),
    11: (8.042867, -3.112047e-01, 2.051553e-01, 3.179146e-02, -6.246174e-02, 1.441722e-02, 0.0, 0.0),
    12: (45.66465, -3.412887e-01, 2.819516e-01, -1.306701e-01, 3.287107e-02, -4.486801e-03, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10678020B2/example-4")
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
