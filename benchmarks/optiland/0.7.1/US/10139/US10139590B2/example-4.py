"""US10139590B2/example-4: camera lens, 6 elements, 6.503 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.503 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (-10.00099, 0.8, (1.58913, 61.13)),  # 1
    (5.87866, 1.442, None),
    (15.98098, 2.241, (1.755, 52.32)),
    (-58.12316, 1.575, None),
    (INF, -0.299, None),  # 5: stop
    (9.34195, 3.207, (1.755, 52.32)),
    (-12.30363, 0.15, None),
    (11.09745, 0.75, (1.6336, 23.61)),
    (4.78907, 0.202, None),
    (6.03036, 3.944, (1.53156, 55.12)),  # 10
    (-6.66667, 0.706, None),
    (-7.40234, 1.647, (1.6336, 23.61)),
    (348.16478, 0.5, None),
    (INF, 0.9, (1.5168, 64.2)),
    (INF, 2.96, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    8: (-5.9944319, -9.5659648e-19, -2.9083043e-03, -3.7418935e-04, 3.8344217e-04, 9.8097355e-05, -1.0301517e-04, -5.6641325e-06, 9.7579996e-06, 1.6355916e-06, -9.0061115e-07, -7.35057e-08, 3.5265204e-08, 1.2424844e-09, -5.2658029e-10),
    9: (-0.36051067, -4.27435e-17, -3.4671969e-03, 1.5822128e-03, 1.1603818e-03, -1.9833712e-04, -3.2788528e-04, -2.1391664e-05, 6.3249074e-05, -1.6114846e-06, -3.979592e-06, 6.3128791e-08, 1.3504653e-07, -1.3611728e-09, -1.7597228e-09),
    10: (0.0742736, -9.6056684e-18, 5.9884842e-04, 2.3274874e-03, 4.2346243e-04, -2.0507391e-04, -2.0803166e-04, 7.6985591e-06, 3.208483e-05, -1.5166325e-06, -1.8262163e-06, 5.0724801e-08, 5.495744e-08, -7.9835785e-10, -6.4104696e-10),
    11: (-5.9532357, -1.8651424e-18, 7.8171071e-03, -1.1528104e-03, -9.8711024e-04, 6.7560419e-04, -3.9866319e-05, -9.539004e-05, 1.8424683e-05, 5.0580043e-06, -1.0785462e-06, -1.6465192e-07, 3.2311419e-08, 1.9359987e-09, -3.6066282e-10),
    12: (-5.9159295, 2.8418413e-18, 1.547607e-02, -2.5474922e-04, -4.8249285e-03, 1.9744677e-03, 2.8079053e-04, -4.0968499e-04, 4.2795538e-05, 3.4177218e-05, -6.9470856e-06, -1.2920513e-06, 3.5455598e-07, 1.8293899e-08, -6.2728574e-09),
    13: (2.7747755, -3.5573997e-17, 1.1899661e-02, -2.3553584e-03, -1.0970347e-03, 8.9928711e-04, -2.3843648e-04, 1.2044925e-06, -3.6278611e-07, 3.7819919e-06, -6.139115e-07, -3.6209486e-08, 9.2817683e-09, 1.3001623e-10, -5.6615547e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10139590B2/example-4")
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
