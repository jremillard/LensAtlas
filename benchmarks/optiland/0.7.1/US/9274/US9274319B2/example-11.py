"""US9274319B2/example-11: miniature camera lens, 5 elements, 3.767 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.767 / 2.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.262, None),  # 1: stop
    (1.36643, 0.635, (1.54488, 54.87)),
    (43.66, 0.092, None),
    (-3.14515, 0.263, (1.6335, 23.62)),
    (43.91061, 0.249, None),  # 5
    (4.96666, 0.288, (1.6335, 23.62)),
    (8.1862, 0.367, None),
    (-1.86301, 0.529, (1.54488, 54.87)),
    (-1.15019, 0.458, None),
    (7.28772, 0.36, (1.54488, 54.87)),  # 10
    (1.48475, 0.408, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.535, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-0.8292948, -1.4199015e-01, 9.9423248e-01, -2.9012865e+00, 1.0914357e+01, -4.2455525e+01, 9.9393349e+01, -1.091224e+02, -4.9239027e+00, 1.5042827e+02, -1.603692e+02, 6.1730441e+01, 1.5110475e+00, -5.007604e+00),
    3: (3.5243395, -7.9996585e-01, 1.5898231e+01, -1.2969356e+02, 5.8096944e+02, -1.4995077e+03, 2.0528634e+03, -6.6652093e+02, -2.1292565e+03, 2.8451465e+03, -2.7887501e+02, -1.9723278e+03, 1.5752735e+03, -3.93195e+02),
    4: (-5.2569412, 2.4238286e-01, 5.1544244e-01, -2.8983841e+00, 4.3126438e+00, -4.7765606e+00, 2.5859546e+01, -7.6950299e+01, 8.2840177e+01, -8.2185567e-02, -3.8987967e+01, -2.9688448e+01, 6.4229151e+01, -2.4502191e+01),
    5: (9.000183, 1.1298094e-01, 8.5316246e-01, -2.8519256e+00, 3.7476907e+00, -3.0509825e+00, 5.5782053e+00, -9.9070953e+00, 1.3366021e+00, 1.4771896e+01, 9.2018156e-01, -4.2900106e+01, 4.8473671e+01, -1.690658e+01),
    6: (7.9449996, -1.2232526e-01, 3.4529635e-01, -1.2565484e+00, -4.6652262e-01, 2.8202009e+00, 2.5897781e+01, -1.1536623e+02, 1.8151862e+02, -1.2754393e+02, 8.3859688e+01, -1.5807075e+02, 1.6937206e+02, -6.1389335e+01),
    7: (7.7012842, 1.0028839e-01, -4.7221366e-01, -8.378881e-01, 7.1614707e+00, -1.5259984e+01, 1.086465e+01, 5.1480077e+00, -1.123061e+01, 6.3433638e+00, -6.6537125e+00, 7.763482e+00, -3.1403309e+00, 1.1529994e-01),
    8: (-0.30375441, -4.0286705e-01, 5.7723215e+00, -3.292876e+01, 1.037045e+02, -1.8547548e+02, 1.6274798e+02, 5.523062e+00, -1.5045958e+02, 1.2295234e+02, -2.1335247e+01, -1.6212538e+01, 6.0877177e+00, 6.3569772e-02),
    9: (-1.28709793, 2.3945755e-01, -1.2594768e+00, 3.9904439e+00, -7.6586255e+00, 8.190558e+00, -1.64895e+00, -7.3716775e+00, 8.6329509e+00, -2.4964147e+00, -1.2369939e+00, 5.3790357e-01, 2.3616181e-01, -1.0658729e-01),
    10: (7.3956604, -2.8807613e-01, 1.5408703e-01, -1.3195829e-01, 4.6437454e-01, -5.9579287e-01, 1.8307057e-01, 1.9184636e-01, -1.2887296e-01, -5.4990833e-02, 9.2705449e-02, -4.52794e-02, 1.0662748e-02, -1.0325438e-03),
    11: (-0.83824501, -5.2826117e-01, 3.7883825e-01, 1.6127654e-01, -4.4407479e-01, 2.6587597e-01, 1.0636022e-04, -7.6291561e-02, 3.2142495e-02, -1.2376816e-03, 1.4377558e-04, -1.9563885e-03, 8.7469519e-04, -1.1444433e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9274319B2/example-11")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
