"""US9274319B2/example-4: miniature camera lens, 5 elements, 3.75 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.75 / 2.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.262, None),  # 1: stop
    (1.43885, 0.635, (1.54488, 54.87)),
    (-13.81865, 0.1, None),
    (-2.29167, 0.263, (1.6335, 23.62)),
    (-21.8264, 0.24, None),  # 5
    (4.85071, 0.263, (1.6335, 23.62)),
    (6.46919, 0.354, None),
    (-1.96456, 0.511, (1.54488, 54.87)),
    (-1.03042, 0.446, None),
    (-26.11317, 0.327, (1.54488, 54.87)),  # 10
    (1.72738, 0.408, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.64, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-0.86285982, -5.4234818e-02, -1.1819791e-01, 2.6241389e+00, -7.9323217e+00, 1.3167649e+01, -2.5466405e+01, 4.4798603e+01, -2.3135765e+01, -4.1168856e+01, 3.6126687e+01, 4.5167107e+01, -6.6909343e+01, 2.2906379e+01),
    3: (-8.0076611, -3.1977046e-01, 6.207518e+00, -4.7552452e+01, 2.1775767e+02, -6.0797014e+02, 9.6842286e+02, -5.9880217e+02, -6.6124841e+02, 1.5953742e+03, -1.1639155e+03, 1.8095955e+02, 1.8323577e+02, -7.216269e+01),
    4: (-7.1243782, 4.7969938e-01, 8.4351606e-02, 4.3908215e-01, -1.9342767e+01, 6.5929115e+01, -6.4529964e+01, -6.126686e+01, 1.2963567e+02, 6.5777501e+01, -2.5888581e+02, 1.6157272e+02, -1.1278136e+00, -1.8606587e+01),
    5: (9.000048, 4.7327909e-01, 6.0950527e-03, -1.9826252e+00, 2.9522632e-01, 1.6440532e+01, -4.1345649e+01, 3.7918438e+01, -6.4575122e+00, 8.4136618e+00, -4.7121013e+01, 5.4842045e+01, -2.5712614e+01, 4.4022586e+00),
    6: (-10.8442398, -4.7892243e-02, -1.6164317e-01, 6.9405485e+00, -5.0018582e+01, 1.4658593e+02, -1.9373147e+02, 6.6223449e+01, 2.1711729e+01, 2.4042348e+02, -5.3939285e+02, 4.0698032e+02, -9.738758e+01, -8.5024431e+00),
    7: (8.9235922, 9.1654143e-02, 5.2246119e-03, -2.7778854e+00, 8.8248022e+00, -8.7679024e+00, -1.7315292e+01, 7.8492511e+01, -1.4622206e+02, 1.4984421e+02, -5.9580203e+01, -3.3782352e+01, 4.4029934e+01, -1.2959937e+01),
    8: (0.324312, -7.7067437e-01, 1.2192175e+01, -7.9203457e+01, 2.8820455e+02, -6.3379339e+02, 8.3228049e+02, -5.3848211e+02, -9.49603e+01, 4.9714801e+02, -4.4021903e+02, 2.0561553e+02, -5.5140373e+01, 7.180082e+00),
    9: (-1.67170753, 1.5693595e-01, -6.0103921e-01, 2.6618617e-01, 4.7051699e+00, -1.7168568e+01, 2.8910623e+01, -2.3853611e+01, 4.2860504e+00, 7.238819e+00, -3.2801218e+00, -2.1588996e+00, 1.9395197e+00, -4.0497145e-01),
    10: (-2.0719747, -3.5562368e-01, 2.0267353e-01, 1.8414479e-01, 9.3260807e-02, -5.5053436e-01, 3.5015027e-01, 4.5157945e-02, -1.3115015e-01, 7.3887197e-02, -3.4671609e-02, 1.3344559e-02, -2.8389257e-03, 2.2595546e-04),
    11: (-1.086143262, -6.0725587e-01, 5.5763959e-01, -1.0206528e-01, 1.4056369e-01, -5.5181593e-01, 5.8217227e-01, -2.534613e-01, 2.2533443e-02, 1.265594e-02, 4.4837489e-03, -6.3548912e-03, 1.9856344e-03, -2.1370545e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9274319B2/example-4")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
