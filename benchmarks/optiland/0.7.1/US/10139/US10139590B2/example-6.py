"""US10139590B2/example-6: miniature camera lens, 6 elements, 6.55 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.55 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (-12.14555, 1.776, (1.58913, 61.13)),  # 1
    (5.95384, 1.556, None),
    (INF, 2.459, (1.53156, 55.12)),
    (-8.56836, 1.031, None),
    (INF, -0.161, None),  # 5: stop
    (10.3724, 3.414, (1.755, 52.32)),
    (-10.3724, 0.224, None),
    (13.37265, 0.9, (1.6336, 23.61)),
    (4.59151, 0.185, None),
    (7.11373, 3.935, (1.53156, 55.12)),  # 10
    (-8.59472, 0.513, None),
    (-16.60786, 1.613, (1.6336, 23.61)),
    (17.47623, 0.3, None),
    (INF, 0.9, (1.5168, 64.2)),
    (INF, 3.26, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (0.0, -1.6743394e-18, -1.3814853e-03, -1.9117629e-03, 1.9175794e-03, -3.7457426e-04, -2.5197162e-04, 1.2096037e-04, 3.7169415e-06, -1.0160836e-05, 9.8052225e-07, 3.5858272e-07, -5.7194678e-08, -4.5723709e-09, 9.3905882e-10),
    4: (-4.5125808, -1.5041264e-18, -3.1222245e-03, 1.8276427e-03, -1.2026467e-03, 2.4192347e-04, 1.500515e-04, -6.3310562e-05, -4.2322075e-06, 4.1371081e-06, 4.2252341e-08, -8.5789186e-08, -1.5736199e-08, 1.9767841e-11, 7.1276796e-10),
    8: (-5.6875697, 1.3131547e-18, -1.0841737e-02, -1.7450137e-03, 2.0614099e-03, 1.2592922e-04, -2.091342e-04, -4.3616835e-06, 1.4081e-05, 5.73208e-07, -7.967473e-07, -2.6135779e-08, 2.6872469e-08, 4.1629453e-10, -3.7509514e-10),
    9: (-0.09128628, 2.1335825e-19, -1.2582168e-02, -2.8066712e-03, 1.3451749e-03, 9.6883199e-04, -1.8805522e-04, -1.4810761e-04, 3.8636047e-05, 6.0110341e-06, -2.4515069e-06, -1.1095355e-07, 9.5454157e-08, -1.2346253e-09, -1.6749647e-09),
    10: (0.3070884, 9.4457943e-18, 3.703808e-03, -9.8791002e-04, -2.2885611e-03, 1.2375859e-03, 2.5001224e-04, -2.0701515e-04, -3.189043e-06, 1.3175804e-05, -1.3521333e-07, -4.2051345e-07, -3.8640407e-10, 4.9832649e-09, 2.5687554e-10),
    11: (-6.0, -8.3163155e-19, 2.344207e-03, 4.5847056e-04, -8.5479317e-04, 5.6898761e-04, -2.6192266e-04, -1.1631903e-04, 8.6807061e-05, 9.2583623e-06, -1.0102199e-05, -3.9831954e-07, 5.8672944e-07, 7.3434633e-09, -1.3563464e-08),
    12: (-3.6919965, 0.0, -1.8047519e-03, 2.8084684e-03, -3.8535926e-03, 6.8374809e-04, 4.731439e-04, -2.4315516e-04, 1.7043075e-06, 2.330663e-05, -3.6632413e-06, -9.3133915e-07, 2.4364923e-07, 1.3672992e-08, -5.1568292e-09),
    13: (-1.94345117, 1.2683034e-17, 4.2863339e-04, -3.889629e-03, 3.64118e-03, -9.9084546e-04, -6.4241972e-04, 4.2414778e-04, -3.1086598e-05, -2.1756051e-05, 1.8115394e-06, 7.9376826e-07, -3.8905737e-08, -9.0666643e-09, -8.0259026e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10139590B2/example-6")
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
