"""US9383553B2/example-4: miniature camera lens, 7 elements, 6.162 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.162 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.48632, 0.75, (1.6893, 53.08)),  # 1
    (10.80971, 0.127, None),
    (INF, 0.15, None),  # 3: stop
    (35.17514, 0.624, (1.63351, 23.63)),
    (10.37528, 0.15, None),  # 5
    (20.04085, 0.757, (1.54492, 55.89)),
    (-9.63855, 0.203, None),
    (18.63615, 0.623, (1.63351, 23.63)),
    (11.89701, 0.539, None),
    (-3.73217, 1.843, (1.54492, 55.89)),  # 10
    (-2.07798, 0.15, None),
    (3.20325, 0.81, (1.63351, 23.63)),
    (1.85774, 0.501, None),
    (2.47691, 0.685, (1.54492, 55.89)),
    (2.08567, 0.9, None),  # 15
    (INF, 0.25, (1.51633, 64.14)),
    (INF, 0.693, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (-8.9144537, -7.8830916e-04, 1.3200254e-02, -8.8584474e-03, 1.0566888e-02, -1.0979505e-02, 5.1924039e-03, -9.5030906e-04, -5.8726564e-05),
    2: (-24.377575, 1.3410326e-04, -1.0437511e-02, 4.5930375e-03, -1.1647704e-02, 1.5575236e-02, -1.1795601e-02, 4.4758202e-03, -7.0890306e-04),
    4: (-50.99983, -4.7310627e-04, -1.9966188e-02, -7.4149894e-04, -4.1888731e-04, 9.8492134e-03, -1.0518998e-02, 5.7121053e-03, -1.3732643e-03),
    5: (-51.0, 1.0284664e-03, -2.4184716e-02, 1.709188e-02, -4.1233687e-02, 5.3004726e-02, -4.1930236e-02, 1.8796389e-02, -3.5729859e-03),
    6: (-51.0, -4.2885214e-04, -1.2114095e-02, 5.6415341e-03, -2.2434555e-02, 1.5366576e-02, -7.8105174e-03, 1.5052602e-03, 6.0291071e-05),
    7: (-10.3256029, -1.6687338e-03, -1.7417148e-02, -6.6562134e-02, 1.2170772e-01, -1.1651298e-01, 5.8811831e-02, -1.6093325e-02, 1.9164681e-03),
    8: (7.3471769, -3.8225797e-03, -4.3205722e-02, -4.3357555e-02, 4.7095847e-02, -2.1585069e-02, -1.2527834e-03, 1.9620398e-03, 1.0974531e-05),
    9: (12.550829, -1.8592976e-04, -1.9951286e-02, -2.1962129e-02, 2.1624267e-02, -1.2805979e-02, 5.4917569e-03, -1.3043391e-03, 1.3942379e-04),
    10: (-2.0262879, -8.985545e-05, 4.428816e-03, -1.2419787e-02, 1.8627009e-03, 1.1664584e-03, -1.031714e-04, 5.3041432e-05, -2.2849549e-05),
    11: (-0.63506358, -6.6388659e-02, 7.7861326e-02, -2.7114852e-02, -3.7615993e-03, 5.1534452e-03, -9.4443458e-04, -1.6485034e-04, 6.3981725e-05),
    12: (-0.56081012, -6.1694824e-02, 5.2997444e-03, -1.0266072e-03, 5.3972329e-04, -7.1362655e-05, -6.9164061e-05, 1.7181845e-05, -8.3968329e-07),
    13: (-4.8106062, -2.5334079e-02, 9.6406897e-03, -3.0928994e-03, 4.7552897e-04, 1.5055369e-05, -2.3675791e-05, 3.6223194e-06, -1.2451413e-07),
    14: (-1.26661692, -5.4923231e-03, -5.4734481e-02, 2.1226037e-02, -1.3285021e-03, -8.344599e-04, 1.9608613e-04, -1.4361497e-05, 2.1282876e-07),
    15: (-3.3097169, 4.1612874e-03, -3.3017451e-02, 1.4287908e-02, -1.9796139e-03, -2.2893345e-04, 1.1160781e-04, -1.3970917e-05, 6.2887532e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9383553B2/example-4")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))
