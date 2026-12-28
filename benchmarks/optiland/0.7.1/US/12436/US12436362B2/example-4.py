"""US12436362B2/example-4: telephoto lens, 16 elements, 484.57 mm, f/8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 484.57 / 8.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (116.95962, 1.82, (1.6223, 53.2)),  # 1
    (72.65796, 5.213, (1.7888, 28.43)),
    (165.69621, 0.5, None),
    (53.9469, 11.081, (1.43875, 94.66)),
    (-728.47996, 15.443, None),  # 5
    (83.21011, 4.824, (1.497, 81.54)),
    (-220.46326, 1.0, (1.744, 44.89)),
    (46.98049, 1.45, None),
    (64.94271, 7.096, (1.497, 81.54)),
    (-62.06779, 1.0, (1.95375, 32.31)),  # 10
    (-2619.53574, 26.698, None),
    (INF, 19.832, None),  # 12: stop
    (103.79521, 4.337, (1.61413, 40)),
    (-41.96013, 1.0, (1.88202, 37.22)),
    (-136.34103, 3.091, None),  # 15
    (-202.18659, 1.0, (2.0196, 21.45)),
    (33.55018, 1.0, None),
    (41.1475, 3.041, (1.74077, 27.76)),
    (-108.5708, 3.869, None),
    (-40.05056, 3.015, (1.861, 37.1)),  # 20
    (-18.20497, 1.01, (1.6968, 55.53)),
    (48.04218, 3.051, None),
    (50.01594, 2.905, (1.71736, 29.51)),
    (-116.27807, 46.613, None),
    (41.28704, 2.971, (1.60342, 38.01)),  # 25
    (-52.85698, 1.003, None),
    (-45.30116, 1.0, (1.72903, 54.04)),
    (45.32915, 71.387, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 0.907, None),  # 30
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    15: (0.0, -3.7418222e-07, 8.797081e-09, -1.0732301e-09, -2.9365013e-11, 5.1196407e-12, -3.6920194e-13, -1.811079e-15, 8.3715559e-16, 3.9727656e-17, -6.7477332e-18, -5.7618651e-19, 1.5437966e-19, -1.950428e-21, -1.8681474e-21, 1.481088e-22, 6.3254031e-24, -6.6797294e-25),
    20: (0.0, 1.3101668e-06, -2.6405023e-07, 5.3293497e-08, -2.1794087e-09, -3.3655739e-10, -7.9635859e-12, 2.0030643e-12, 6.3533297e-14, 2.1353974e-14, 2.1194082e-15, -1.0345907e-16, -8.137354e-17, 2.0937352e-18, 2.2999648e-19, 9.4099255e-21, 1.8091349e-21, -2.0879582e-22),
    27: (0.0, 5.0245534e-06, 6.627562e-08, 4.2967933e-09, 2.8683789e-11, 1.5903809e-12, 4.3624945e-13, 4.4868894e-14, 8.8700412e-15, -9.5804711e-16, 5.1114224e-16, -1.8647397e-17, -2.5397318e-18, 4.0101805e-19, -6.5668278e-20, -6.9807525e-21, -2.1232098e-21, 3.8129434e-22),
    28: (0.0, 4.4278513e-06, 1.5270597e-07, 1.0887032e-09, 1.8939101e-10, 1.1379491e-11, 7.414366e-14, -1.1972586e-13, -3.4264014e-14, -3.4919214e-15, 5.7223295e-16, 1.2514907e-16, 2.8323171e-18, 1.4011707e-18, -6.3140199e-20, -5.2939978e-21, 8.0227523e-23, -1.9017918e-22),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12436362B2/example-4")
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
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[27:-1])
)
print(json.dumps(out))
