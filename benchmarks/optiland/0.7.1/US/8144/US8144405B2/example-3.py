"""US8144405B2/example-3: wide-angle lens, 4 elements, 0.87 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.87 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.49, 1.2, (1.7725, 49.6)),  # 1
    (3.9435, 2.49, None),
    (-2.6335, 1.1, (1.53389, 56)),
    (2.6663, 0.78, None),
    (2.4573, 2.15, (1.61396, 25.5)),  # 5
    (65.5898, 0.45, None),
    (INF, 0.15, None),  # 7: stop
    (-3.7962, 1.5, (1.53389, 56)),
    (-0.9741, 1.164, None),
    (INF, 0.6, (1.5168, 64.2)),  # 10
    (INF, 1.18, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (-1.0, 1.1747109e-01, -1.9018252e-02, -1.3844296e-03, 4.8501857e-05, 7.6617494e-05, 2.4987325e-05, 4.7265381e-07, -1.724697e-06, -6.7736176e-07, -1.8981728e-07, 3.4595852e-09, 1.9021957e-08, 7.0225147e-09, 3.0934273e-09, -2.2185989e-10, -3.1821893e-10, -8.9128124e-11, 2.6496924e-11),
    4: (-1.0, 8.1172341e-02, 8.8732724e-02, -8.0510691e-02, 2.9557254e-02, 2.3190165e-02, 6.1250327e-03, -1.1468235e-03, -2.3468087e-03, -1.6750249e-03, -8.7706143e-04, -3.1791157e-04, -3.708283e-05, 3.3242871e-05, 7.2742731e-05, 5.2719259e-05, 2.2188352e-05, -4.4704606e-06, -7.5111483e-06),
    5: (-1.0, 7.0856743e-02, -8.853551e-02, 9.6198743e-02, 3.5582338e-03, -4.7992996e-03, -2.8122882e-03, -2.6164186e-03, -9.6843377e-04, 8.425894e-04, 4.7399626e-04, 1.8967481e-04, 6.2450673e-05, 8.0491317e-06, -1.2407662e-05, -2.4495707e-05, -3.6144366e-05, -5.530045e-06, 1.0664779e-05),
    6: (-1.0, -8.4280868e-02, 3.9962618e-01, -3.9119366e-01, -1.5156699e-01, 2.1357603e-01, 3.6326261e-01, 2.2137766e-01, -5.1534829e-02, -4.5406833e-01, -8.0112072e-01, -6.908544e-01, 3.6764029e-01, 2.6950446e-01, 3.7341682e+00, -1.5058683e+00, 3.0929629e+00, -1.0260925e+01, 5.7524184e+00),
    8: (-1.0, -2.1173061e-02, -1.3823737e-01, -1.1399805e+00, 5.9746751e+00, -7.003857e+00, -1.2012259e+01, -1.2940092e+00, 5.6628258e+01, 7.5191307e+01, -9.9033645e+01, -2.831543e+02, -1.9405051e+02, 1.8768774e+02, 5.2689482e+02, 2.0133402e+03, 9.8134027e+02, -8.0552025e+03, 4.7259112e+03),
    9: (-1.0, 1.8546373e-02, -6.8889899e-02, -9.2800629e-03, -3.6351424e-02, 6.1536486e-02, 1.7377767e-02, -4.3074747e-02, -5.4358771e-02, -2.5234064e-02, 1.6770187e-02, 4.2522522e-02, 4.2028205e-02, 1.9565977e-02, -1.1833646e-02, -3.7769518e-02, -4.3712422e-02, -1.7711454e-02, 4.9576935e-02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8144405B2/example-3")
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
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
print(json.dumps(out))
