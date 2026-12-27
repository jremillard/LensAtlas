"""US9274319B2/example-7: miniature camera lens, 5 elements, 3.826 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.826 / 2.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.40767, 0.641, (1.54488, 54.87)),
    (-9.83659, 0.112, None),
    (-2.42423, 0.275, (1.6335, 23.62)),
    (69.74598, 0.255, None),  # 5
    (4.71474, 0.281, (1.6335, 23.62)),
    (6.49833, 0.38, None),
    (-1.90504, 0.524, (1.54488, 54.87)),
    (-1.06918, 0.471, None),
    (-11.99865, 0.354, (1.54488, 54.87)),  # 10
    (1.83277, 0.408, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.482, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-1.25387995, -1.2108971e-01, -1.6320763e-01, 6.7872343e+00, -2.8032242e+01, 4.8976817e+01, -2.5206855e+01, -4.6081241e+01, 8.9458274e+01, -5.9174619e+01, 5.6737468e+00, 1.6476693e+01, -1.130346e+01, 2.7292099e+00),
    3: (-11.000009, -1.2616134e+00, 2.4311833e+01, -1.9173218e+02, 8.3411397e+02, -2.100585e+03, 2.8499484e+03, -1.1643528e+03, -1.9399095e+03, 2.1428917e+03, 1.2427912e+03, -3.408221e+03, 2.2154681e+03, -5.0346587e+02),
    4: (-1.11309304, 4.8849889e-01, 9.7344465e-01, -5.4123915e+00, 2.6697445e+00, 1.8226113e+01, -1.8603726e+01, -4.2038277e+01, 6.3700173e+01, 3.0279918e+01, -6.5012405e+01, -3.8418526e+01, 8.4965026e+01, -3.1604017e+01),
    5: (-11.000009, 3.7199068e-01, 2.9893156e-01, -2.5096218e+00, 4.3888843e+00, 2.7997711e+00, -2.9781939e+01, 4.8042566e+01, 4.2698928e+00, -9.6972205e+01, 1.2177533e+02, -7.5109246e+01, 3.0019274e+01, -7.3907198e+00),
    6: (-6.750334, 1.6606073e-01, -1.1109723e+00, 4.3310918e+00, -2.5189389e+01, 8.4868527e+01, -1.2001491e+02, -1.5635857e+01, 2.0975378e+02, -1.1271735e+02, -1.4300352e+02, 1.2178101e+02, 3.6465963e+01, -4.007209e+01),
    7: (9.000009, 8.1808756e-03, 2.1928292e-02, -5.3214958e-01, -4.6553334e-01, 5.6673603e+00, -1.0949152e+01, 7.9826853e+00, -6.4384686e+00, 1.2065571e+01, 1.3818045e+00, -2.9587431e+01, 3.0152934e+01, -9.4105584e+00),
    8: (0.6181914, 5.4894637e-02, -3.631552e+00, 3.371109e+01, -1.4369376e+02, 3.483177e+02, -4.8798434e+02, 3.2400874e+02, 5.9915975e+01, -2.4266492e+02, 8.756018e+01, 8.3718692e+01, -7.7836362e+01, 1.8565257e+01),
    9: (-2.0116597, 1.6410926e-01, -2.1382469e+00, 9.7819479e+00, -2.6166887e+01, 4.574199e+01, -5.6922321e+01, 5.7519198e+01, -5.3477012e+01, 4.4329416e+01, -2.8044601e+01, 1.173789e+01, -2.8304059e+00, 2.9692006e-01),
    10: (-11.000015, -4.1351382e-01, 2.0685786e-01, 2.8515367e-01, -6.297565e-02, -3.6133859e-01, 2.1212622e-01, 5.3531033e-02, -4.7994342e-02, -1.1869924e-02, 1.0372074e-02, -2.3138292e-04, -6.4392027e-04, 8.0226256e-05),
    11: (-1.26583118, -6.2636623e-01, 4.5803563e-01, 3.2740894e-01, -6.7622051e-01, 3.900807e-01, -7.9616843e-02, -1.0325713e-03, -8.3168406e-03, 9.7299034e-03, -3.7663742e-03, 5.7787457e-04, 3.2625287e-05, -1.6221991e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9274319B2/example-7")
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
