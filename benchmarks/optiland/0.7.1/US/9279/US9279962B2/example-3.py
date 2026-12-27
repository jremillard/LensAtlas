"""US9279962B2/example-3: miniature camera lens, 5 elements, 4.092 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.092 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.06, None),  # 1: stop
    (1.33237, 0.586, (1.54488, 54.87)),
    (-31.65355, 0.054, None),
    (-5.6012, 0.25, (1.63351, 23.63)),
    (5.00349, 0.265, None),  # 5
    (-9.56049, 0.282, (1.63351, 23.63)),
    (-10.93035, 0.515, None),
    (-2.8239, 0.498, (1.54488, 54.87)),
    (-1.20981, 0.789, None),
    (-1.22318, 0.25, (1.54488, 54.87)),  # 10
    (-99.98693, 0.2, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.506, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A11
    2: (-4.4872594, 5.2089733e-01, -3.9232645e+00, 2.236342e+01, -7.081548e+01, 1.3165075e+02, -1.4411779e+02, 8.6302763e+01, -2.1944584e+01),
    3: (-9.9654561, 3.0563812e-01, -2.394005e+00, 9.8368648e+00, -2.405647e+01, 3.5582129e+01, -3.0691069e+01, 1.358959e+01, -2.2684794e+00),
    4: (-12.821633, -4.3135665e-01, 9.7819968e+00, -6.4424773e+01, 2.2293304e+02, -4.455454e+02, 5.17989e+02, -3.2573359e+02, 8.5720312e+01),
    5: (-17.50561, 4.782225e-01, -5.2210139e+00, 3.2361952e+01, -1.0661733e+02, 2.0473102e+02, -2.3019396e+02, 1.4099403e+02, -3.6238434e+01),
    6: (-6.8244475, 3.5551633e-01, -5.4775517e+00, 2.7572239e+01, -8.6855532e+01, 1.7232273e+02, -2.0896856e+02, 1.4146909e+02, -4.0855849e+01),
    7: (12.979393, 1.1867798e-01, -2.5053922e+00, 1.1437798e+01, -3.1936946e+01, 5.6406705e+01, -6.092935e+01, 3.664257e+01, -9.3076677e+00),
    8: (-17.679111, 6.6875006e-02, -1.4909012e+00, 4.1868736e+00, -5.8485906e+00, 4.4097454e+00, -1.5944757e+00, 1.7217442e-01, 1.1457512e-02),
    9: (-2.0054967, 4.7467943e-02, -7.7125821e-01, 2.346658e+00, -3.6786415e+00, 3.3026858e+00, -1.668105e+00, 4.5908837e-01, -6.1808885e-02),
    10: (-1.50406826, 1.8886483e-01, -6.8850567e-02, 2.250271e-02, -2.0948163e-01, 2.5950557e-01, -1.3000262e-01, 2.9758806e-02, -2.566419e-03),
    11: (6.1037937, 2.6348023e-02, 3.9114416e-02, -1.4067144e-01, 1.3022761e-01, -6.3369684e-02, 1.7923288e-02, -2.7995682e-03, 1.8662753e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9279962B2/example-3")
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
