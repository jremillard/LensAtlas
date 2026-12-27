"""US9575289B2/example-5: miniature camera lens, 5 elements, 4.026 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.026 / 2.29

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.41052, 0.608, (1.544, 55.9)),  # 1
    (-16.42701, -0.017, None),
    (INF, 0.166, None),  # 3: stop
    (-10.04807, 0.2, (1.634, 23.8)),
    (3.40681, 0.512, None),  # 5
    (13.26741, 0.2, (1.634, 23.8)),
    (12.54925, 0.365, None),
    (-3.24669, 0.745, (1.544, 55.9)),
    (-1.12831, 0.274, None),
    (-4.46022, 0.715, (1.535, 56.3)),  # 10
    (1.67583, 0.313, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.302, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-4.713263, 2.1059987e-01, -1.6164829e-01, 1.6358254e-01, -1.0185979e-01, 2.0432277e-02, -1.5076664e-02, 2.1595518e-03),
    2: (-581.4879, -6.6508881e-03, 4.0303497e-02, -1.4957427e-01, 2.8412403e-01, -3.2905815e-01, 1.4162631e-01, 1.2167173e-02),
    4: (-241.6888, 3.3295115e-02, 3.5887947e-02, 1.8839479e-01, -6.1297055e-01, 8.4877381e-01, -3.8448328e-01, -1.6489199e-02),
    5: (-7.273626, 6.6290687e-02, 5.4499763e-02, 1.7218482e-01, -2.912617e-01, 2.3773499e-01, -4.6795744e-02, 1.6558675e-01),
    6: (-947.4281, -2.6750366e-01, -1.8277152e-01, 2.0488593e-01, -2.6265705e-01, 1.9532079e-01, 4.1441729e-03, 8.3132458e-05),
    7: (-633.0939, -2.0635849e-01, -9.5711932e-02, 1.0748005e-01, -2.601351e-02, 3.2701336e-02, -3.7921004e-03, -4.5643707e-03),
    8: (4.797505, 1.859463e-02, 3.4073434e-02, -1.5173523e-01, 2.0047444e-01, -1.0466098e-01, 1.8965462e-02, 3.2339593e-04),
    9: (-4.033323, -1.2853708e-01, 1.1494795e-01, -9.9336505e-02, 4.7565049e-02, -8.2426299e-03, 1.048562e-04, -2.6904188e-05),
    10: (-9.710388, -6.0351997e-02, -6.8819454e-03, 1.077701e-02, -1.1149303e-03, -2.1239538e-04, 1.5288996e-05, 2.9798736e-06),
    11: (-9.264423, -6.4273204e-02, 1.7457938e-02, -5.8954018e-03, 1.1760298e-03, -1.2407935e-04, 4.4806071e-06, 1.4233917e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9575289B2/example-5")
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
