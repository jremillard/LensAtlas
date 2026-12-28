"""US9019634B2/example-5: camera lens, 6 elements, 0.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.8 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.292, 1.0001, (1.7725, 49.6)),  # 1
    (3.4283, 2.29671, None),
    (-12.69, 1.00002, (1.5339, 55.9)),
    (1.1175, 1.44071, None),
    (12.729, 1.70001, (1.614, 25.5)),  # 5
    (-6.0091, 0.97245, None),
    (INF, 0.20001, None),  # 7: stop
    (4.064, 1.58288, (1.755, 52.3)),
    (-3.3251, 0.41197, None),
    (-2.8664, 0.60212, (1.9229, 18.9)),  # 10
    (11.4601, 0.10004, None),
    (2.7559, 1.51327, (1.5339, 55.9)),
    (-2.0718, 0.5, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 1.4108, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    3: (-1.0, 3.643916e-02, 1.520542e-03, -1.5869927e-03, -7.4041968e-04, -2.3121409e-04, 1.0711704e-04),
    4: (-1.0, 1.0397204e-03, 3.5459035e-02, 1.1221998e-02, 8.0430069e-04, -2.5624775e-03, -2.9953419e-03),
    5: (-1.0, 2.2021753e-03, 3.1903225e-03, 1.4680107e-03, 4.1097489e-04, -1.0872744e-04, -3.5401918e-04),
    6: (-1.0, 2.7203228e-03, -3.0250466e-04, -1.5782089e-03, -7.3104029e-04, 3.1495283e-04, 9.314649e-04),
    12: (-1.0, -1.4097279e-02, 1.6998102e-03, 2.7475822e-03, 1.4708821e-03, 4.1535737e-04, -6.7314304e-05),
    13: (-1.0, -2.8468327e-03, 2.1065897e-02, 1.0101608e-02, 3.1517777e-03, 3.7552387e-04, -3.5028229e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9019634B2/example-5")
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
