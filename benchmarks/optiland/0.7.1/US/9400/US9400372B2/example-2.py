"""US9400372B2/example-2: miniature camera lens, 5 elements, 3.727 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.727 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.24, None),  # 1: stop
    (1.42048, 0.631, (1.54488, 54.87)),
    (-12.03216, 0.093, None),
    (-2.35189, 0.25, (1.6335, 23.62)),
    (-15.85399, 0.264, None),  # 5
    (5.86443, 0.251, (1.6335, 23.62)),
    (8.52954, 0.379, None),
    (-1.99169, 0.577, (1.54488, 54.87)),
    (-1.15622, 0.497, None),
    (8.15354, 0.36, (1.54488, 54.87)),  # 10
    (1.26808, 0.408, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.41, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-0.8250093, 6.0187145e-01, -1.1236136e+01, 7.9379374e+01, -2.6440639e+02, 3.6305131e+02, 1.8406598e+02, -9.6975384e+02, -5.5442005e+02, 5.6279827e+03, -9.957848e+03, 8.6950515e+03, -3.9285563e+03, 7.3606656e+02),
    3: (-8.1982468, -2.3751967e-01, 5.3256838e+00, -4.2759692e+01, 1.9149192e+02, -4.6253743e+02, 4.1199525e+02, 6.8553588e+02, -2.3199029e+03, 2.4345224e+03, -5.2492614e+02, -1.06675e+03, 9.2105602e+02, -2.3285797e+02),
    4: (-4.7179221, 3.1405798e-01, 1.2740142e+00, -4.7281485e+00, -1.2761436e+00, 3.2799373e+01, -7.5338273e+01, 1.0148956e+02, -1.3420517e+02, 1.4930036e+02, -3.1749844e+01, -1.4068569e+02, 1.496312e+02, -4.6641213e+01),
    5: (-7.5201534, 4.2687117e-01, 9.7047578e-02, -2.3815085e+00, 4.0155805e+00, 3.11599e+00, -2.046718e+01, 2.5710872e+01, -3.1020144e+00, -1.3913356e+01, 1.1819218e-01, 1.3896952e+01, -9.0085425e+00, 1.701084e+00),
    6: (4.1300872, 5.4230059e-02, -3.6934208e-01, 3.476738e-01, -4.2767182e+00, 1.6554719e+01, -1.5429063e+01, -3.9435444e+01, 9.6894363e+01, -3.4861053e+01, -9.0414353e+01, 1.017489e+02, -2.7295578e+01, -3.8703461e+00),
    7: (-1.30213015, -3.1430421e-02, 4.0607054e-01, -2.574563e+00, 8.7412679e+00, -2.1713974e+01, 3.1833737e+01, -1.7558333e+01, -1.2526331e+01, 1.5426587e+01, 7.7661523e+00, -1.3175765e+01, 2.1608123e+00, 1.17985e+00),
    8: (-0.68099656, -1.0394298e-01, -1.0091655e+00, 1.6810339e+01, -8.0283981e+01, 1.9210807e+02, -2.2189174e+02, -3.5599512e+00, 3.6778743e+02, -4.7674112e+02, 2.2884046e+02, 2.6557385e+01, -6.7043074e+01, 1.853529e+01),
    9: (-1.24833107, 4.3210747e-01, -3.5351434e+00, 1.6952345e+01, -4.7457842e+01, 7.8488373e+01, -6.9937201e+01, 1.4041085e+01, 3.7111677e+01, -4.1135217e+01, 1.7328168e+01, -1.1871056e+00, -1.4095774e+00, 3.4756616e-01),
    10: (7.7845468, -3.3751483e-01, -3.3658825e-02, 5.2723164e-01, -4.9138698e-01, 2.9843927e-01, -2.0686267e-01, 4.4733126e-03, 1.3461276e-01, -6.8045543e-02, -1.1130608e-02, 1.6770996e-02, -4.428488e-03, 3.6894054e-04),
    11: (-1.34858579, -6.0897199e-01, 2.0859938e-01, 1.1442684e+00, -2.2072284e+00, 2.0978222e+00, -1.1563791e+00, 3.1324483e-01, -7.7050477e-03, 7.0323642e-03, -2.5487301e-02, 1.3542164e-02, -2.9560817e-03, 2.4139869e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9400372B2/example-2")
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
