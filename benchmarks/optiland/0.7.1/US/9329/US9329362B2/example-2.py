"""US9329362B2/example-2: camera lens, 11 elements, 23.75 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 23.75 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (60.029, 1.5, (1.92286, 20.9)),  # 1
    (23.458, 15.56, None),
    (45.564, 3.37, (1.883, 40.8)),
    (-141.923, 0.3, None),
    (21.932, 4.03, (1.883, 40.8)),  # 5
    (175.645, 1.21, (1.48749, 70.2)),
    (16.192, 2.16, None),
    (38.858, 1.4, (1.58313, 59.5)),
    (23.893, 3.47, None),
    (INF, 7.0, None),  # 10: stop
    (-9.25, 1.3, (1.8061, 40.7)),
    (-12.253, 0.15, None),
    (166.979, 5.32, (1.883, 40.8)),
    (-13.25, 1.22, (1.8081, 22.8)),
    (96.901, 5.03, (1.883, 40.8)),  # 15
    (-22.459, 1.0, None),
    (154.164, 3.93, (1.497, 81.6)),
    (-31.532, 1.21, (1.59551, 39.2)),
    (83.4, 10.0, None),
    (INF, 2.8, (1.5168, 64.2)),  # 20
    (INF, 3.080252, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    8: (-1.0, 4.4789414e-05, -5.6156146e-05, -4.1295918e-05, 2.3891806e-05, -2.851189e-06, -1.7014671e-06, 6.6869374e-07, -4.8321472e-08, -1.7371737e-08, 3.5282654e-09, 1.664838e-11, -6.0182072e-11, 4.044637e-12, 3.4307479e-13, -4.6689975e-14, 2.144287e-16, 1.6074487e-16, -5.737438e-18),
    9: (-1.0, -1.8199505e-04, 1.3361861e-04, -1.6333324e-04, 7.8991714e-05, -1.9064514e-05, 3.2932208e-07, 1.0272231e-06, -2.0794882e-07, -5.6838309e-09, 6.4357877e-09, -4.7842118e-10, -7.5146024e-11, 1.1344431e-11, 1.7442979e-13, -9.6683719e-14, 2.6096248e-15, 2.9995755e-16, -1.4521623e-17),
    11: (-1.0, 3.852416e-04, -4.1965585e-05, 6.5727835e-05, 5.5630509e-05, -3.128801e-05, 8.8527376e-07, 3.2480529e-06, -7.9361355e-07, -3.7619234e-08, 3.7574953e-08, -3.168064e-09, -5.8209765e-10, 1.0219798e-10, 1.2220569e-12, -1.0871487e-12, 3.9646013e-14, 3.7878125e-15, -2.2357412e-16),
    12: (-1.0, 5.3950742e-04, -8.1929323e-05, 7.3385394e-05, 6.3273868e-05, -4.2574766e-05, 8.8416035e-06, 6.0808674e-07, -5.930972e-07, 8.0755737e-08, 6.3776947e-09, -2.8247127e-09, 1.9898867e-10, 2.3822254e-11, -4.6532719e-12, 1.5913901e-13, 2.1175841e-14, -2.1899726e-15, 6.2161425e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9329362B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
print(json.dumps(out))
