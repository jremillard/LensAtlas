"""US9274319B2/example-1: miniature camera lens, 5 elements, 3.767 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.767 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.0, 3.767, None),  # 1: stop
    (1.43576, 0.634, (1.54488, 54.87)),
    (-12.56934, 0.092, None),
    (-2.35699, 0.263, (1.6335, 23.62)),
    (-16.07808, 0.249, None),  # 5
    (5.63909, 0.264, (1.6335, 23.62)),
    (7.63431, 0.367, None),
    (-1.95808, 0.546, (1.54488, 54.87)),
    (-1.14178, 0.458, None),
    (7.75851, 0.354, (1.54488, 54.87)),  # 10
    (1.38745, 0.408, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.547, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-0.84831345, -1.0454134e-01, -2.6958694e-01, 7.2587716e+00, -2.8048064e+01, 3.3826067e+01, 3.9043285e+01, -1.3942081e+02, 6.1642095e+01, 2.0645114e+02, -3.5642456e+02, 2.4498692e+02, -7.7875941e+01, 8.9233794e+00),
    3: (9.000036, -7.264442e-01, 1.2758826e+01, -8.6664213e+01, 3.0477755e+02, -4.6608991e+02, -3.0826969e+02, 2.38361e+03, -3.2749909e+03, -1.1287596e+02, 5.3135126e+03, -6.4714377e+03, 3.4058663e+03, -6.9948882e+02),
    4: (-4.2768625, 4.9022628e-01, 8.2614684e-01, -4.0624899e+00, -1.9765907e+00, 2.8167359e+01, -3.6761845e+01, -2.3187133e+01, 8.1642056e+01, -5.6736613e+01, 5.7746806e+01, -1.31073e+02, 1.2452639e+02, -3.9402224e+01),
    5: (6.7034942, 4.6789121e-01, 2.9825689e-01, -3.2333113e+00, 6.1099143e+00, -3.6440001e+00, -4.4608697e+00, 6.0853642e+00, 6.8606483e+00, -1.5133811e+01, 4.397326e+00, 6.9587903e+00, -6.108213e+00, 1.6181071e+00),
    6: (2.230897, -7.7254782e-03, 1.0063226e-01, -2.2506005e-01, -4.7276044e+00, 2.1493248e+01, -4.0225648e+01, 2.8184446e+01, 8.0057402e+00, -2.0078308e+01, 3.3260149e+01, -7.9379791e+01, 8.31989e+01, -2.9919267e+01),
    7: (-11.00001, 5.0041563e-02, 5.6109469e-05, -7.2677891e-01, 1.8236128e+00, -2.1199288e+00, -5.3998949e-01, 4.0293236e+00, -3.9970522e+00, 1.1727333e+00, -2.4710029e-01, 2.6686835e+00, -3.4001513e+00, 1.2209693e+00),
    8: (0.3383687, -7.1727695e-01, 9.4585234e+00, -5.8147083e+01, 2.0966361e+02, -4.5360653e+02, 5.4934823e+02, -2.1867e+02, -3.4964734e+02, 6.1184295e+02, -4.2873837e+02, 1.5460863e+02, -2.7244814e+01, 1.884451e+00),
    9: (-1.22746098, -2.2305772e-01, 5.0516532e+00, -3.2023084e+01, 1.0331759e+02, -1.8987932e+02, 1.8956656e+02, -5.2522543e+01, -1.0380268e+02, 1.3668683e+02, -6.9790346e+01, 1.236295e+01, 2.129992e+00, -8.3025679e-01),
    10: (5.5610332, -4.2822713e-01, 7.9293467e-02, 4.1716014e-01, -3.6893183e-02, -3.5262732e-01, 7.3058144e-02, 1.1591844e-01, -1.4846381e-02, -2.6262138e-02, 1.9001913e-03, 3.5016404e-03, -4.3132952e-04, -7.9646632e-05),
    11: (-1.37654842, -6.4688393e-01, 6.3746941e-02, 2.1514692e+00, -4.7105049e+00, 5.9567842e+00, -5.2702655e+00, 3.4922808e+00, -1.8850932e+00, 8.9978563e-01, -3.6692393e-01, 1.0952244e-01, -1.9734302e-02, 1.5650554e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9274319B2/example-1")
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
