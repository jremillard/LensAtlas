"""US9400372B2/example-4: miniature camera lens, 5 elements, 3.728 mm, f/1.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.728 / 1.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.24, None),  # 1: stop
    (1.47156, 0.721, (1.54488, 54.87)),
    (-13.82265, 0.101, None),
    (-2.32195, 0.25, (1.6335, 23.62)),
    (-9.70661, 0.23, None),  # 5
    (5.87171, 0.265, (1.6335, 23.62)),
    (8.64828, 0.378, None),
    (-1.93548, 0.496, (1.54488, 54.87)),
    (-1.17425, 0.48, None),
    (7.97812, 0.369, (1.54488, 54.87)),  # 10
    (1.33634, 0.408, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.41, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-0.71089726, -3.2847329e-02, -6.5220458e-01, 6.8716187e+00, -2.6390687e+01, 5.3453751e+01, -5.8208923e+01, 2.2184148e+01, 1.8354971e+01, -5.7995009e+00, -5.4057434e+01, 8.5954914e+01, -5.5329126e+01, 1.362359e+01),
    3: (-8.9914458, -2.1834262e-01, 5.0155264e+00, -4.4118468e+01, 2.1203863e+02, -5.7716808e+02, 8.490299e+02, -5.5549396e+02, 2.2895632e+02, -1.1840333e+03, 2.8746406e+03, -3.0583436e+03, 1.5710218e+03, -3.213746e+02),
    4: (-5.7852614, 3.2363223e-01, -4.375065e-01, 1.0587815e+01, -7.0270431e+01, 2.1510198e+02, -3.5659927e+02, 3.0207279e+02, -5.7307957e+01, -1.220233e+02, 1.3354605e+02, -9.5402017e+01, 5.7178351e+01, -1.6593373e+01),
    5: (-6.3487327, 4.4523814e-01, 1.3331642e-01, -4.6756081e+00, 1.9946714e+01, -4.6355803e+01, 5.3338897e+01, -5.3128507e+00, -5.8359797e+01, 6.9942887e+01, -5.4379635e+01, 5.4089359e+01, -4.0876815e+01, 1.2255864e+01),
    6: (-3.5226232, 6.6564375e-02, 1.2847966e-01, -4.2529904e+00, 1.3400117e+01, -2.133773e+01, 2.8510897e+01, -4.4373077e+01, 3.1637016e+01, 1.2715328e+01, 5.791303e+01, -2.3030818e+02, 2.3485748e+02, -7.9333174e+01),
    7: (1.3694588, 6.0524566e-02, -1.5303547e-01, -6.7699354e-01, 2.7426053e+00, -4.1424862e+00, -8.8539868e-01, 8.3057997e+00, -3.9428406e+00, -6.3981197e+00, 3.3176084e+00, 6.4965074e+00, -6.4018535e+00, 1.5917357e+00),
    8: (1.1454468, 6.3545373e-02, 8.3643967e-01, 4.2602097e-01, -2.4307788e+01, 1.0264213e+02, -1.9726451e+02, 1.5817795e+02, 6.6358185e+01, -2.532331e+02, 2.0692505e+02, -5.6524666e+01, -1.0286255e+01, 6.2728826e+00),
    9: (-1.15599856, 3.3494287e-01, -1.9108191e+00, 8.4121457e+00, -2.1293028e+01, 3.0752827e+01, -2.3248958e+01, 4.144663e+00, 6.9015439e+00, -4.7468513e+00, 2.2577027e-02, 1.118841e+00, -4.8302863e-01, 7.1505833e-02),
    10: (8.956443, -2.6060039e-01, 4.7753666e-02, 1.1501204e-01, -1.1212238e-02, -7.6545604e-02, 9.2784834e-03, 3.3710792e-02, -1.0135766e-02, 2.5935882e-03, -5.7113476e-03, 2.4482247e-03, -8.1891714e-05, -6.6691205e-05),
    11: (-1.25624591, -5.690959e-01, 4.7132417e-01, 4.4966201e-02, -2.5961187e-01, 6.5630304e-02, 9.7340346e-02, -6.5037838e-02, -1.2011628e-04, 6.2736657e-03, 5.8859577e-03, -6.0618387e-03, 1.895653e-03, -2.0859014e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9400372B2/example-4")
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
