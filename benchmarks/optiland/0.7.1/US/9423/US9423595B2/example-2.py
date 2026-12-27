"""US9423595B2/example-2: miniature camera lens, 7 elements, 7.949 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 7.949 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.96655, 1.198, (1.6893, 53.08)),  # 1
    (91.64226, 0.719, (1.99754, 20.51)),
    (15.28224, 0.195, None),
    (INF, 0.216, None),  # 4: stop
    (43.41662, 0.707, (1.54492, 55.89)),  # 5
    (-32.58386, 0.612, None),
    (-22.91356, 0.602, (1.63351, 23.63)),
    (95.22628, 0.225, None),
    (-7.71925, 1.666, (1.6893, 53.08)),
    (-4.10945, 0.15, None),  # 10
    (-9.59269, 0.68, (1.63351, 23.63)),
    (-18.62129, 0.172, None),
    (7.69711, 1.563, (1.54492, 55.89)),
    (2.8462, 0.9, None),
    (INF, 0.25, (1.51633, 64.14)),  # 15
    (INF, 0.509, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (-7.8417535, -2.8260549e-03, 2.4730392e-02, -1.7726625e-02, 1.5894248e-02, -1.2163585e-02, 5.6447891e-03, -1.4173181e-03, 1.4812086e-04),
    2: (-38.316585, 5.1223562e-03, -2.027627e-02, 3.6913183e-02, -4.3246542e-02, 3.0325509e-02, -1.2112691e-02, 2.3925889e-03, -1.5870567e-04),
    3: (-1.049996497, 4.181084e-03, -2.4787977e-02, 5.9355175e-02, -9.4032119e-02, 8.8781576e-02, -4.92503e-02, 1.4711393e-02, -1.7968748e-03),
    5: (-49.056575, 2.5429358e-03, -1.5648018e-02, 2.4189087e-02, -2.6505807e-02, 1.4559488e-02, -1.3513401e-03, -1.8042096e-03, 6.0431335e-04),
    6: (-28.043289, -9.1025475e-03, 3.3377191e-02, -1.0463843e-01, 1.5608548e-01, -1.4133084e-01, 7.6264177e-02, -2.2424896e-02, 2.7157158e-03),
    7: (-49.660736, -5.5346793e-03, -1.2831295e-02, -2.7252769e-02, 2.1465411e-02, -4.1987395e-03, -6.2570609e-03, 3.8081197e-03, -6.7232728e-04),
    8: (-47.091381, -4.8072834e-04, -3.1214218e-02, -3.6762042e-03, 1.8591305e-02, -1.7738283e-02, 8.3174617e-03, -2.080955e-03, 2.9215179e-04),
    9: (-19.227285, 2.3772796e-03, -3.4700632e-02, 1.5668053e-02, -2.452844e-03, -1.3895144e-07, -5.9313587e-04, 5.8862783e-04, -1.3811066e-04),
    10: (0.0, -1.0167386e-02, -1.2476876e-02, 1.0001428e-02, 1.554925e-04, -1.3340342e-03, 2.155929e-04, 3.5474071e-05, -7.152044e-06),
    11: (0.0, -2.276933e-02, 3.7789577e-02, -1.2513459e-02, -1.9442966e-03, 1.1437813e-03, -1.1482563e-05, -1.3549362e-04, 2.9710841e-05),
    12: (-24.890684, -1.1018698e-02, 2.8377439e-02, -1.0478673e-02, -4.2454129e-04, 3.5563182e-04, 1.2764248e-05, 2.8106295e-06, -1.8296876e-06),
    13: (-2.0682938, 1.1230516e-02, -6.7937845e-02, 2.6818848e-02, -1.6062661e-03, -1.0361138e-03, 2.4952241e-04, -2.1947651e-05, 6.9223454e-07),
    14: (-6.8491234, 1.3236962e-02, -3.2552051e-02, 1.370581e-02, -2.0385504e-03, -2.4382594e-04, 1.39838e-04, -2.064147e-05, 1.1030325e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9423595B2/example-2")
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
print(json.dumps(out))
