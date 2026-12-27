"""US10241306B2/example-6: telephoto lens, 19 elements, 484.265 mm, f/4.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 484.265 / 4.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (185.654, 13.0, (1.48749, 70.23)),  # 1
    (725.665, 47.516, None),
    (88.3, 19.0, (1.4586, 90.2)),
    (460.0, 0.2, (1.63493, 23.9)),
    (425.73, 25.711, None),  # 5
    (159.278, 3.5, (1.6968, 55.53)),
    (52.456, 16.678, (1.43875, 94.66)),
    (642.788, 1.115, None),
    (75.639, 14.502, (1.43875, 94.66)),
    (-169.631, 3.0, (1.7725, 49.6)),  # 10
    (88.384, 49.365, None),
    (126.793, 7.012, (1.6668, 33.05)),
    (1509.702, 7.032, None),
    (INF, 19.0, None),  # 14: stop
    (272.463, 2.2, (1.8081, 22.76)),  # 15
    (-188.242, 0.9, (1.7725, 49.6)),
    (35.183, 25.039, None),
    (31.52, 1.0, (1.90366, 31.32)),
    (21.805, 5.171, (1.51633, 64.14)),
    (-215.706, 3.6, None),  # 20
    (208.803, 3.155, (1.85478, 24.8)),
    (-41.327, 0.9, (1.6968, 55.53)),
    (23.298, 4.989, None),
    (-30.877, 0.9, (1.6968, 55.53)),
    (862.133, 3.3, None),  # 25
    (54.469, 7.881, (1.60342, 38.03)),
    (-21.833, 2.48, (1.92286, 20.88)),
    (-32.743, 10.3, None),
    (53.974, 5.9, (1.6668, 33.05)),
    (-60.924, 2.5, (1.92286, 20.88)),  # 30
    (691.964, 17.325379, None),
]

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, 1e-10, -5e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10241306B2/example-6")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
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
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
