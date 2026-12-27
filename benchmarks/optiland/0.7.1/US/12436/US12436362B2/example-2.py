"""US12436362B2/example-2: telephoto lens, 15 elements, 484.699 mm, f/8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 484.699 / 8.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (165.29116, 3.118, (1.76182, 26.61)),  # 1
    (462.34337, 0.25, None),
    (79.99791, 7.722, (1.43875, 94.66)),
    (-722.19261, 26.383, None),
    (103.25703, 4.011, (1.497, 81.54)),  # 5
    (-288.93722, 1.0, (1.741, 52.68)),
    (68.57748, 1.675, None),
    (121.52425, 4.871, (1.497, 81.54)),
    (-91.73266, 1.0, (2.001, 29.13)),
    (-2064.06757, 37.678, None),  # 10
    (INF, 26.633, None),  # 11: stop
    (88.85054, 3.742, (1.53172, 48.85)),
    (-76.55264, 1.0, (1.762, 40.1)),
    (-215.08054, 4.212, None),
    (91.02453, 1.0, (1.95, 29.37)),  # 15
    (39.14861, 2.358, None),
    (171.72037, 1.759, (1.6398, 34.47)),
    (-228.05648, 14.356, None),
    (-37.91138, 2.42, (1.88385, 37.2)),
    (-21.55543, 1.01, (1.603, 65.46)),  # 20
    (46.2706, 2.031, None),
    (58.54407, 2.608, (1.60342, 38.01)),
    (-159.28131, 84.375, None),
    (50.59766, 2.721, (1.60342, 38.01)),
    (372.63168, 2.542, None),  # 25
    (356.24703, 1.0, (1.713, 53.94)),
    (56.21281, 34.656, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 0.915, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    19: (0.0, 1.2310001e-06, -3.1692887e-07, 5.610117e-08, -1.6458538e-09, -3.0569453e-10, -8.0230084e-12, 1.791517e-12, 6.5467919e-15, 1.2624242e-14, 1.2091921e-15, -1.0981006e-16, -1.3019794e-17, -2.361972e-19, 9.3556594e-20, -1.94231e-20, 2.1929154e-21, -5.8564201e-23),
    26: (0.0, 4.9963713e-06, 9.6612829e-08, 9.6351569e-09, 5.3253226e-10, 1.1204552e-11, -1.9995893e-13, -5.3373723e-14, -1.8532006e-15, 1.4315466e-16, 3.7933392e-17, 5.21858e-19, -1.0401005e-19, 5.6780182e-21, 7.8724335e-21, -2.59355e-22, -3.6824357e-23, -3.996697e-25),
    27: (0.0, 4.2913664e-06, 3.598936e-07, 2.7515987e-09, 6.552164e-12, 1.660787e-11, 2.4300791e-12, 1.9861127e-13, 8.4746363e-15, -7.9861382e-16, -1.90388e-17, 2.1045208e-17, -2.9692512e-18, -6.5726475e-20, -1.2658965e-20, 4.3377732e-21, -6.0096735e-23, -1.1074175e-23),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12436362B2/example-2")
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[26:-1])
)
print(json.dumps(out))
