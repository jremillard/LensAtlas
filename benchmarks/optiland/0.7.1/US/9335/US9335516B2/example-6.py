"""US9335516B2/example-6: miniature camera lens, 5 elements, 3.843 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.843 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.23, None),  # 1: stop
    (1.36426, 0.647, (1.544, 55.9)),
    (18.14375, 0.08, None),
    (-28.85319, 0.21, (1.65, 21.4)),
    (3.77563, 0.406, None),  # 5
    (-21.51869, 0.238, (1.65, 21.4)),
    (-11.4509, 0.364, None),
    (-2.05464, 0.574, (1.544, 55.9)),
    (-1.03765, 0.297, None),
    (20.06432, 0.504, (1.53, 55.8)),  # 10
    (1.29036, 0.551, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.397, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-4.4006377, 2.2172628e-01, -1.2407953e-01, 1.3575886e-01, -8.3195209e-02, 3.9895256e-02, -9.8107378e-03),
    3: (0.0, -4.5816987e-02, 1.240061e-01, -1.459902e-01, 2.0454782e-01, -2.7379359e-01, 1.7253749e-01),
    4: (-9.9999989, -5.3462678e-02, 2.2277804e-01, -4.5071228e-02, -4.5274167e-01, 6.5193559e-01, -2.7293723e-01),
    5: (-1.65797776, 2.8145658e-02, 1.6560053e-01, -3.5004945e-02, -1.4745114e-01, 2.0998357e-01, 4.3756024e-02),
    6: (451.10611, -1.510837e-01, -1.0073188e-01, 1.9916719e-01, -1.4039032e-01, 5.6236977e-02, 0.0),
    7: (92.98822, -1.0706321e-01, -6.355715e-02, 9.3853112e-02, -2.0036792e-02, 1.9382039e-02, 0.0),
    8: (0.8534786, 7.8723363e-02, 1.5488795e-02, -1.7474253e-01, 2.1764941e-01, -1.1202135e-01, 2.2671933e-02),
    9: (-3.5739608, -2.4392438e-02, 5.451684e-02, -7.7444005e-02, 4.773704e-02, -1.2924309e-02, 1.0797829e-03),
    10: (0.0, -2.6646448e-02, -1.9148505e-02, 8.3518124e-03, -6.6539755e-04, -1.1204555e-04, 1.5702424e-05),
    11: (-7.9217794, -4.6782156e-02, 1.2516841e-02, -4.6597727e-03, 1.0382126e-03, -1.3650096e-04, 8.0180736e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9335516B2/example-6")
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
