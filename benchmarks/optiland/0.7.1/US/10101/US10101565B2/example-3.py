"""US10101565B2/example-3: camera lens, 7 elements, 19.146 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 19.146 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.17427, 0.46, (1.5927, 35.31)),  # 1
    (6.80509, 2.219, (1.883, 40.76)),
    (32.7984, 1.188, None),
    (INF, 1.425, None),  # 4: stop
    (-19.11103, 0.555, (1.69895, 30.13)),  # 5
    (8.50562, 3.15, (1.883, 40.76)),
    (-17.3692, 1.15, None),
    (-6.54879, 1.542, (1.56867, 58.5)),
    (-9.44298, 4.497, None),
    (80.82271, 1.5, (1.68201, 31.43)),  # 10
    (34.16046, 0.281, None),
    (32.80578, 4.32, (1.883, 40.76)),
    (77.88003, 3.0, None),
    (INF, 1.3, (1.49784, 54.98)),
    (INF, 1.159, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    8: (-1.0, 1.3782299e-03, -3.6997291e-03, 3.3681619e-03, -7.5986859e-04, -5.3532224e-04, 4.3160944e-04, -1.0650521e-04, -2.6087214e-05, 3.1009563e-05, -7.7830763e-06, -1.7600284e-06, 1.2281032e-06, -9.1421069e-08, -6.0783155e-08, 1.2422757e-08, 5.0752964e-10, -3.2668466e-10, 2.3708789e-11),
    9: (-1.0, 1.6676754e-03, -1.8335552e-03, 1.174885e-03, -1.2035532e-05, -1.8794551e-04, 5.178932e-05, 7.2448503e-06, -5.7510225e-06, 6.1824664e-07, 2.443337e-07, -7.3809381e-08, -1.4270243e-09, 2.9376492e-09, -1.9038881e-10, -5.5421623e-11, 5.8875105e-12, 3.962256e-13, -5.2236758e-14),
    10: (-1.0, 7.1558711e-03, -4.8021486e-03, 7.1422544e-04, 1.6874481e-04, -6.9018764e-05, 8.1274057e-07, 2.4123158e-06, -1.9081862e-07, -4.5534305e-08, 5.3486267e-09, 5.5415356e-10, -8.1215531e-11, -4.5610356e-12, 7.6746496e-13, 2.2461072e-14, -4.1642606e-15, -4.9134821e-17, 9.82285e-18),
    11: (-1.0, 5.5995896e-03, -2.8094446e-03, 1.4207462e-04, 1.3115271e-04, -2.6803727e-05, -1.3953091e-06, 8.5543702e-07, -3.0913949e-08, -1.2229615e-08, 9.4454276e-10, 8.3877411e-11, -9.9256894e-12, -1.6272599e-13, 4.397461e-14, -6.9589357e-16, -6.3239958e-17, 3.2487669e-18, -8.5354671e-20),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10101565B2/example-3")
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
