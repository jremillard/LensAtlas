"""US9335516B2/example-3: miniature camera lens, 5 elements, 4.041 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.041 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.24, None),  # 1: stop
    (1.22739, 0.6, (1.544, 55.9)),
    (16.66942, 0.08, None),
    (-11.11222, 0.25, (1.632, 23.4)),
    (3.37193, 0.28, None),  # 5
    (-10.0009, 0.315, (1.632, 23.4)),
    (-6.64616, 0.58, None),
    (-1.80097, 0.423, (1.544, 55.9)),
    (-1.1111, 0.327, None),
    (9.78928, 0.479, (1.544, 55.9)),  # 10
    (1.3253, 0.3, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.531, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-4.3381677, 2.8123464e-01, -3.3413343e-02, -2.9948498e-01, 8.8512995e-01, -1.0030084e+00, 5.1102554e-01),
    3: (-21.000009, 3.0173843e-02, -5.7066427e-02, 2.560554e-01, -3.4546171e-01, 8.6542672e-02, 4.2674329e-01),
    4: (-19.360256, 8.8527938e-02, -2.7557653e-01, 1.4978768e+00, -4.0549113e+00, 5.3757986e+00, -2.5727448e+00),
    5: (3.1592871, 3.9010611e-02, 6.1201812e-01, -2.5120439e+00, 6.4735985e+00, -8.8002747e+00, 5.4661814e+00),
    6: (-21.000009, -1.087011e-01, -1.1235219e-01, 3.8889601e-01, -1.4973461e+00, 2.608485e+00, -2.0180162e+00),
    7: (8.8446774, -3.0962616e-02, -1.6409197e-01, 4.0907835e-01, -5.7174013e-01, 3.8571528e-01, -8.8634714e-02),
    8: (0.8692553, 3.9554427e-02, 8.2430378e-02, -4.9953188e-01, 6.9566669e-01, -3.971198e-01, 8.8929039e-02),
    9: (-6.0856043, -2.0224009e-01, 2.7940171e-01, -4.633035e-01, 4.0050573e-01, -1.5490879e-01, 2.2140292e-02),
    10: (9.000009, -1.004043e-01, -5.0118459e-03, 2.1849697e-02, -7.3116409e-03, 1.0176325e-03, -5.3653919e-05),
    11: (-9.2715165, -7.4387761e-02, 2.759548e-02, -9.6732991e-03, 1.8699468e-03, -1.7511759e-04, 6.2835899e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9335516B2/example-3")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
