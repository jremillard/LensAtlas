"""US9709775B2/example-5: miniature camera lens, 6 elements, 3.002 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.002 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.129, None),  # 1: stop
    (1.52994, 0.481, (1.54492, 55.89)),
    (5.55305, 0.254, None),
    (11.00085, 0.262, (1.63351, 23.63)),
    (2.36924, 0.1, None),  # 5
    (2.85627, 0.416, (1.54492, 55.89)),
    (5.41383, 0.199, None),
    (-19.04865, 0.45, (1.54492, 55.89)),
    (-0.90518, 0.1, None),
    (-2.71159, 0.365, (1.63351, 23.63)),  # 10
    (-2.96668, 0.1, None),
    (4.52761, 0.275, (1.54492, 55.89)),
    (0.78739, 0.4, None),
    (INF, 0.145, (1.51633, 64.14)),
    (INF, 0.447, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    2: (-1.6976377, -2.3148382e-02, 1.5858869e-01, -3.8696791e-01, 1.3455817e+00, -3.578589e+00, 5.202208e+00, -3.4686147e+00, 5.4746539e-01),
    3: (0.7371847, 1.1823386e-02, -2.616113e-01, 7.586605e-01, -2.1156964e+00, 2.2430552e+00, 6.1693864e-02, -2.4284013e+00, 1.3633281e+00),
    4: (-26.885072, 3.0025616e-02, -6.7918992e-01, 1.4111395e+00, -4.2811265e+00, 7.1638941e+00, -6.1295724e+00, 3.7331631e-01, 2.0861388e+00),
    5: (-42.793719, 5.5452932e-02, -4.6284434e-01, 2.6182431e+00, -9.2118443e+00, 1.7347343e+01, -1.8760568e+01, 1.0655077e+01, -2.3045209e+00),
    6: (-19.546396, -6.965644e-02, 3.6376386e-01, -1.1722732e+00, 1.9404018e+00, -3.6074642e-01, -2.6924542e+00, 2.9985438e+00, -1.0369343e+00),
    7: (-24.26773, -1.4702377e-01, 9.2779496e-01, -5.5255924e+00, 1.6902639e+01, -2.9666269e+01, 3.0212412e+01, -1.6658101e+01, 3.8209797e+00),
    8: (27.694409, 1.8335851e-02, -4.5152552e-01, 6.84868e-01, -1.56055e-01, -5.1751592e-02, -1.3195191e-01, -1.9748691e-03, 3.5305152e-02),
    9: (-3.7422177, -1.143259e-01, 1.5798883e-01, -7.6592736e-01, 2.3357449e+00, -3.67082e+00, 3.9282227e+00, -2.3750912e+00, 5.6520515e-01),
    10: (-6.2977099, -2.5161724e-02, 1.8073674e-01, 2.019475e-02, -1.9650813e-01, -7.9599266e-02, 1.0860707e-01, 6.3978363e-02, -4.5123591e-02),
    11: (-47.270026, -2.5088384e-02, -6.9346772e-03, -4.2904036e-02, 2.4493077e-02, 3.7301804e-03, 1.585938e-03, -1.8882748e-03, 1.0295558e-04),
    12: (-12.81285, -2.2903117e-01, -2.8815692e-01, 3.975858e-01, -6.367863e-02, -7.0842975e-02, 3.439157e-02, -5.2209117e-03, 1.7549639e-04),
    13: (-5.0797604, -1.1894201e-01, -1.6884388e-01, 3.2597927e-01, -1.9365904e-01, 1.6166184e-02, 3.2514155e-02, -1.4861819e-02, 2.0863763e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9709775B2/example-5")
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
