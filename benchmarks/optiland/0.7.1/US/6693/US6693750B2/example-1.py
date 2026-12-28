"""US6693750B2/example-1: zoom lens, 21 elements, 71.4 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22
EPD = 71.4 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (136.2696, 2.2, (1.804, 46.58)),  # 1
    (65.921, 9.0, (1.49782, 82.52)),
    (184.6175, 0.1, None),
    (73.1041, 8.9, (1.49782, 82.52)),
    (435.0246, 14.1595, None),  # 5
    (65.0851, 1.8, (1.84666, 23.78)),
    (51.8175, 1.92, None),
    (63.216, 8.7, (1.64, 60.09)),
    (1772.4929, 2.52314, None),
    (-1067.204, 1.9, (1.741, 52.67)),  # 10
    (34.3923, 6.835, None),
    (-61.8566, 1.8, (1.48749, 70.41)),
    (39.434, 7.0, (1.80518, 25.43)),
    (-223.2401, 1.803, None),
    (-64.5266, 1.9, (1.8044, 39.59)),  # 15
    (872.3457, 34.06279, None),
    (-599.1428, 3.9, (1.49782, 82.52)),
    (-73.5485, 0.2, None),
    (93.8405, 8.0, (1.49782, 82.52)),
    (-48.567, 2.0, (1.741, 52.67)),  # 20
    (-149.5043, 7.92945, None),
    (INF, 1.0, None),  # 22: stop
    (117.0055, 2.0, (1.80518, 25.43)),
    (44.695, 7.0, (1.6968, 55.52)),
    (-325.3499, 0.1, None),  # 25
    (76.1777, 3.5, (1.603, 65.47)),
    (152.3247, 19.0, None),
    (INF, 1.6216, None),
    (376.5966, 3.8, (1.84666, 23.78)),
    (-57.886, 1.5, (1.741, 52.67)),  # 30
    (50.043, 3.9, None),
    (-246.5579, 1.5, (1.741, 52.67)),
    (102.2448, 2.6784, None),
    (INF, 4.0, None),
    (-427.7771, 4.0, (1.49782, 82.52)),  # 35
    (-58.2736, 0.1, None),
    (68.1118, 7.5, (1.741, 52.67)),
    (-60.14, 2.0, (1.84666, 23.78)),
    (-641.0882, 66.21049, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6693750B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
