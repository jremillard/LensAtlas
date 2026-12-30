"""Zoom lens, 5 elements, 0.66 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.033  # no value depends on it
DISTANCE = 404.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.9088, 0.65119, -0.66737, 0.4954, -0.26323, 0.097613, -0.024518, 0.0039658, -0.00037181, 1.5307e-05),
    2: (0.0652, 0.37792, -1.0715, 10.595, -40.376, 83.612, -103.25, 74.636, -29.003, 4.6731),
    3: (0.2043, -0.34732, 0.95981, -2.3267, 1.5388, 6.0047, -19.583, 25.218, -15.351, 3.6366),
    4: (3.198, -0.28703, 1.2621, -5.6391, 17.33, -34.437, 42.572, -29.773, 9.0726, -0.11113),
    5: (22.1647, -0.28377, -1.098, 85.469, -1028.3, 7288.9, -33342.0, 96915.0, -163210.0, 122370.0),
    6: (43.1719, -1.9037, 12.426, 263.23, -8714.7, 137430.0, -1317400.0, 7648500.0, -24591000.0, 33618000.0),
    7: (-22.5293, -2.0625, 47.769, -1665.3, 41939.0, -671080.0, 6737500.0, -41170000.0, 139930000.0, -202760000.0),
    8: (-0.7248, -1.9212, 11.805, -77.689, 342.86, 800.76, -22161.0, 126800.0, -321830.0, 313900.0),
    9: (11.7497, -0.98031, 8.3824, -64.655, 419.16, -1768.8, 4680.1, -7580.6, 6902.0, -2712.0),
    10: (-0.1409, 0.33109, 0.0046224, 8.5742, -60.407, 310.29, -1038.2, 2277.4, -2833.1, 1472.4),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1.3988, 0.24, 1.55),  # 1
    (1.294, 0.7569, None),
    (1.8212, 0.7934, 1.67),
    (-4.9885, 0.2702, None),
    (-2.7908, 0.2627, 1.55),  # 5
    (-2.9609, 0.1, None),
    (1.3141, 0.2407, 1.67),
    (1.2299, 0.1588, None),
    (2.8197, 0.5526, 1.54),
    (-0.7253, 0.2887, None),  # 10
    (INF, 0.2121, 1.52),
    (INF, 0.6226, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11808928B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
