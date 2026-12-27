"""US9423594B2/example-2: miniature camera lens, 6 elements, 2.16 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.16 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.0325, 1.03, (1.53385, 53.84)),  # 1
    (-5.3465, 0.07, None),
    (INF, 0.0, None),  # 3: stop
    (2.3398, 0.84, (1.53385, 53.84)),
    (-0.8334, 0.08, None),  # 5
    (-1.6442, 0.26, (1.63351, 23.63)),
    (11.9546, 0.59, None),
    (-0.4769, 0.34, (1.53385, 53.84)),
    (-0.6706, 0.07, None),
    (3.3301, 0.46, (1.53385, 53.84)),  # 10
    (-1.6631, 0.07, None),
    (2.5557, 0.26, (1.53385, 53.84)),
    (1.0527, 0.2, None),
    (INF, 0.14, (1.51633, 64.14)),
    (INF, 0.55, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    4: (-22.254331, -8.296425e-02, 5.8012406e-01, -1.3880219e+00, 1.417509e+00, -4.240308e-01, -2.4325307e+00, 5.2591035e+00, -5.9308076e+00),
    5: (-0.50243464, 1.7562297e-01, -9.4256775e-02, 3.1305863e-01, -7.6929597e-01, -4.5087924e-01, 2.869038e-01, -9.4503071e-01, 3.5521844e+00),
    6: (-9.605655, 1.6933839e-01, -4.1371889e-01, 2.078441e-01, -1.104151e+00, -6.0082104e-01, 1.5003401e+00, 1.3353114e-01, 1.4229815e+00),
    7: (-7.8645514, 2.1285311e-02, -2.1963719e-01, 1.130033e+00, -3.3204324e+00, 3.6811758e+00, -1.3173951e+00, -1.6884701e-01, 7.8540546e-02),
    8: (-1.062750709, -2.0519749e-01, 2.3675714e+00, -8.1928179e+00, 1.7025675e+01, -1.7870968e+01, 6.7234244e+00, 3.1579545e+00, -2.6937231e+00),
    9: (-1.35355724, -3.819003e-01, 1.611381e+00, -4.6519419e+00, 6.633496e+00, -4.1607705e+00, -3.7994339e-01, 1.8563963e+00, -5.6132405e-01),
    10: (-1.89535009, -3.7983565e-02, -9.1944001e-02, -1.9161514e-02, -3.8145361e-03, 7.5039531e-04, 8.9495816e-04, -2.3194459e-03, -7.2329123e-03),
    11: (0.0, 1.2603318e-01, 1.2247164e-02, -5.2411105e-03, -5.1396127e-03, -2.501476e-03, -7.1839187e-04, 1.0925089e-03, 2.2189818e-03),
    12: (-0.57941753, 9.414571e-02, -1.08728e+00, 1.2472911e+00, -4.6499603e-01, -1.753475e-01, 2.290713e-01, -7.8055581e-02, 8.9845915e-03),
    13: (-11.000024, 1.3637624e-01, -4.7885629e-01, 3.1642781e-01, 1.0219628e-01, -2.5838529e-01, 1.4742108e-01, -3.8895446e-02, 4.3076485e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9423594B2/example-2")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
