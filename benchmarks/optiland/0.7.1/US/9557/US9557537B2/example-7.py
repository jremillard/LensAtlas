"""US9557537B2/example-7: wide-angle lens, 17 elements, 1 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-6.2003, 0.6078, (1.491, 57.58)),  # 1: stop
    (-36.423, 0.5679, None),
    (5.6678, 0.2604, (1.744, 44.78)),
    (2.662, 1.5298, None),
    (-14.1931, 0.2605, (1.7725, 49.6)),  # 5
    (4.5361, 2.4048, None),
    (13.2085, 0.2604, (1.744, 44.78)),
    (5.9217, 0.8188, None),
    (-117.0475, 0.2902, (1.72342, 37.95)),
    (-14.3406, 1.893, None),  # 10
    (7.6008, 0.6187, (1.64769, 33.79)),
    (-32.2068, 0.026, None),
    (18.2225, 0.6567, (1.51633, 64.14)),
    (-7.2155, 0.2428, None),
    (-6.9134, 0.217, (1.618, 63.33)),  # 15
    (2.9627, 0.9222, (1.51742, 52.43)),
    (-30.0614, 3.6277, None),
    (5.6418, 0.217, (1.80518, 25.42)),
    (3.2615, 0.6711, (1.48749, 70.23)),
    (-5.3783, 0.0407, None),  # 20
    (3.3579, 0.217, (1.51742, 52.43)),
    (7.2873, 0.3499, None),
    (-3.8692, 0.2171, (1.7725, 49.6)),
    (2.1757, 0.0712, None),
    (2.8689, 0.5032, (1.64769, 33.79)),  # 25
    (15.5764, 0.0982, None),
    (2.4929, 0.7043, (1.51633, 64.14)),
    (-3.2526, 0.026, None),
    (5.2633, 0.217, (1.834, 37.16)),
    (1.5184, 0.0131, None),  # 30
    (1.5577, 0.6171, (1.48749, 70.23)),
    (-8.6825, 3.7954, None),
    (INF, 0.2605, (1.50847, 61.19)),
    (INF, -0.008082, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A13
    1: (-0.2, 2.81618e-02, 2.23318e-02, -9.62266e-03, 7.21296e-04, 2.29973e-04, -1.64136e-05, -5.96855e-06, 1.78638e-07, 1.10876e-07, 6.78425e-09, -2.10773e-09),
    2: (-3.79783, 3.14683e-02, 1.39977e-02, -3.58424e-03, -6.46777e-04, -2.50305e-04, 9.89257e-05, 2.43042e-05, -1.29621e-07, -1.36897e-06, -4.38822e-07, 1.03418e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557537B2/example-7")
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
# From surface 32, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[31:-1])
)
print(json.dumps(out))
