"""US9329363B2/example-2: miniature camera lens, 5 elements, 3.91 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.91 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.093, None),  # 1: stop
    (1.96884, 0.797, (1.54488, 54.87)),
    (-2.96396, 0.1, None),
    (-7.11245, 0.277, (1.63351, 23.63)),
    (4.27421, 0.485, None),  # 5
    (-1.47205, 0.484, (1.54488, 54.87)),
    (-1.05921, 0.12, None),
    (-31.88305, 0.451, (1.63351, 23.63)),
    (-34.40265, 0.189, None),
    (8.19298, 0.55, (1.54488, 54.87)),  # 10
    (1.50599, 0.5, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.54, None),
]

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9
    2: (-9.6712958, -3.7513323e-03, 8.4844111e-01, -2.8125622e+00, 4.1148239e+00, -3.0121711e+00, 7.6012449e-01),
    3: (6.7157007, -4.0587886e-02, 3.2706332e-01, -2.1846583e+00, 4.3950719e+00, -3.807873e+00, 1.2360043e+00),
    4: (-21.00001, 7.0019256e-02, 6.4900708e-02, -1.3375906e+00, 2.4423895e+00, -1.5751326e+00, 3.7475556e-01),
    5: (-20.293003, 2.3115359e-01, -3.4128346e-01, 5.2834327e-01, -8.2664853e-01, 7.7265265e-01, -2.229634e-01),
    6: (-2.644103, -4.875824e-02, 3.0206569e-02, 4.2102326e-01, -5.927449e-01, 3.3415534e-01, -8.486571e-02),
    7: (-4.5123557, -2.8374065e-01, 3.0172653e-01, 1.0445162e-01, -3.7234085e-01, 4.1661536e-01, -1.6770483e-01),
    8: (10.403136, 1.7370397e-01, -3.6937147e-01, 4.7458518e-01, -3.9540754e-01, 1.7608646e-01, -3.1048937e-02),
    9: (19.000009, 1.9935414e-02, -1.7921755e-01, 3.7382926e-01, -3.3708811e-01, 1.3783948e-01, -2.1003455e-02),
    10: (7.427053, -1.8360411e-01, -1.1654024e-01, 4.3062275e-01, -3.3618841e-01, 1.1375091e-01, -1.4640247e-02),
    11: (-5.8541044, -2.1255394e-01, 2.144805e-01, -9.9967184e-02, 2.3749326e-02, -2.2650669e-03, -5.952376e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9329363B2/example-2")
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
