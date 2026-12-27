"""US12613397B2/example-8: camera lens, 13 elements, 56.66 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 56.66 / 1.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (-55.4781, 1.5005, (1.71597, 29.2)),  # 1
    (52.6357, 4.3066, None),
    (68.8911, 6.9165, (1.90277, 37.58)),
    (-65.6648, 9.22, None),
    (51.452, 5.3294, (1.53775, 74.7)),  # 5
    (-208.6059, 2.2852, None),
    (5943.6545, 1.2104, (1.7888, 28.43)),
    (26.573, 4.4173, (2.00272, 19.32)),
    (63.0765, 4.8695, None),
    (INF, 6.6395, None),  # 10: stop
    (-23.8573, 1.5003, (1.80139, 45.45)),
    (-23.984, 0.8152, None),
    (-33.0768, 1.27, (1.62305, 35.7)),
    (49.3561, 8.1326, (1.71698, 55.65)),
    (-30.7939, 0.5002, None),  # 15
    (-49.8275, 1.2501, (1.61346, 37.01)),
    (46.366, 11.6144, (1.56907, 71.3)),
    (-31.5431, 2.2, None),
    (158.7683, 5.314, (1.68948, 31.02)),
    (238.5368, 8.0513, None),  # 20
    (-41.9442, 1.5105, (1.738, 32.33)),
    (70.9843, 6.6239, (2.0509, 26.94)),
    (-209.1484, 20.3478, None),
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 1.0994, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    11: (0.0, 2.3141499e-05, 2.0476056e-07, 5.1639404e-10, -6.565674e-12, -1.562573e-14, 1.3301247e-16, 3.9338744e-19, -3.2855806e-21, 4.5982792e-24),
    12: (0.0, 3.5040371e-05, 1.8774222e-07, 6.8988986e-10, -7.1573836e-12, -7.1690268e-16, 5.8424761e-17, 5.0949835e-20, 9.8202667e-23, -2.1816972e-24),
    19: (0.0, 1.0901635e-05, 4.9742889e-09, 2.9537492e-11, -8.606028e-14, 1.3753977e-16, 6.5295193e-20, -2.5358679e-22, -2.0567368e-25, 6.5435938e-28),
    20: (0.0, 1.0972604e-05, 2.745916e-09, 6.9726952e-11, -1.9723645e-13, 2.1742531e-16, 6.9093173e-19, -8.4826027e-22, -3.2467257e-24, 6.1122298e-27),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12613397B2/example-8")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
print(json.dumps(out))
