"""US9575289B2/example-4: miniature camera lens, 5 elements, 3.987 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.987 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.44433, 0.722, (1.544, 55.9)),  # 1
    (-11.53962, -0.017, None),
    (INF, 0.089, None),  # 3: stop
    (-11.74928, 0.17, (1.634, 23.8)),
    (3.40094, 0.564, None),  # 5
    (16.60964, 0.194, (1.634, 23.8)),
    (10.21639, 0.312, None),
    (-3.06261, 0.77, (1.544, 55.9)),
    (-1.12392, 0.339, None),
    (-5.96488, 0.638, (1.535, 56.3)),  # 10
    (1.67163, 0.347, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.301, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-4.983025, 2.1144277e-01, -1.5985666e-01, 1.6543232e-01, -1.0006688e-01, 2.0147548e-02, -1.4515007e-02, 4.5597603e-03),
    2: (-624.9762, -7.4987926e-03, 4.0209497e-02, -1.4460658e-01, 2.8882759e-01, -3.2602558e-01, 1.3518664e-01, -2.1011903e-02),
    4: (-201.0899, 3.3637918e-02, 3.6498894e-02, 1.8525655e-01, -6.2250114e-01, 8.3042623e-01, -3.9547851e-01, -1.5751736e-03),
    5: (-9.685531, 6.0014643e-02, 5.2736071e-02, 1.7518929e-01, -2.8285203e-01, 2.4906649e-01, -6.9439875e-02, 3.3110032e-02),
    6: (-1705.663, -2.7053758e-01, -1.7273625e-01, 2.2019251e-01, -2.5632464e-01, 1.9502461e-01, 3.6341474e-03, 1.5251735e-02),
    7: (-568.4197, -2.1263794e-01, -9.6350801e-02, 1.0435177e-01, -2.8099038e-02, 3.1153821e-02, -3.1496613e-03, -1.4075313e-03),
    8: (5.058541, -3.49394e-03, 3.1212838e-02, -1.5135765e-01, 2.0093158e-01, -1.0432419e-01, 1.9114192e-02, 2.6970775e-04),
    9: (-3.90392, -1.3929282e-01, 1.1492849e-01, -9.9465152e-02, 4.7404386e-02, -8.3952823e-03, 9.2404116e-05, -3.0115262e-05),
    10: (-49.77346, -6.0625735e-02, -7.020377e-03, 1.0750296e-02, -1.120038e-03, -2.1351911e-04, 1.5037617e-05, 2.9012945e-06),
    11: (-7.957944, -5.7178891e-02, 1.7590357e-02, -5.8838015e-03, 1.177015e-03, -1.2412733e-04, 4.4139992e-06, 1.3509229e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9575289B2/example-4")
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
