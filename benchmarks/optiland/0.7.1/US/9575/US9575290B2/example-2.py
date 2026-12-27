"""US9575290B2/example-2: miniature camera lens, 5 elements, 4.14 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.14 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.20953, 0.557, (1.54488, 54.87)),  # 1
    (6.34736, 0.035, None),
    (INF, 0.066, None),  # 3: stop
    (-12.41916, 0.334, (1.63351, 23.63)),
    (3.59086, 0.243, None),  # 5
    (1.51945, 0.253, (1.54488, 54.87)),
    (1.53247, 0.506, None),
    (22.97492, 0.347, (1.63351, 23.63)),
    (11.07829, 0.258, None),
    (1.59864, 0.455, (1.54488, 54.87)),  # 10
    (1.31294, 0.5, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.418, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.5034002, 2.7523193e-03, 8.3810939e-02, -3.1555637e-01, 5.2597344e-01, -6.172308e-01, 3.1068326e-01, -1.8390534e-01),
    2: (0.0, -1.091617e-01, 9.7155408e-02, -1.687749e-01, -5.4165804e-03, -8.8550197e-01, 1.915813e+00, -1.0901241e+00),
    4: (8.9999996, 3.8018349e-02, 1.8719409e-01, -3.709449e-02, -4.1299418e-01, -8.265589e-01, 3.1122672e+00, -2.0018729e+00),
    5: (2.1182039, 7.4686573e-02, 9.4484787e-01, -3.8655127e+00, 1.4807325e+01, -3.5451241e+01, 4.6271911e+01, -2.3829567e+01),
    6: (-0.3, -2.5245366e-01, 4.0275021e-01, -8.4792305e-01, 1.7966091e+00, -2.8519073e+00, 2.5499657e+00, -9.2434443e-01),
    7: (0.0, -1.9177048e-01, 1.0816451e-01, 5.6363101e-02, -2.2196894e-01, 1.4907902e-01, -2.2808436e-03, -1.8580023e-02),
    8: (-0.63, -7.2840681e-02, -6.4988376e-02, 3.1706121e-01, -6.0114459e-01, 4.5768624e-01, -1.2424004e-01, 2.9764653e-03),
    9: (-0.72000474, -3.146509e-01, 3.7165461e-01, -2.5672764e-01, 6.9520019e-02, -2.3578346e-03, 3.8205068e-03, -2.0117135e-03),
    10: (-3.9053284, -6.2831023e-01, 4.619246e-01, -1.5678321e-01, 2.3561103e-02, 1.8528115e-04, -4.7352427e-04, 3.9996048e-05),
    11: (-5.9895168, -3.2033794e-01, 2.3376089e-01, -1.2413305e-01, 4.5585865e-02, -1.0279032e-02, 1.241316e-03, -5.969252e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9575290B2/example-2")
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
