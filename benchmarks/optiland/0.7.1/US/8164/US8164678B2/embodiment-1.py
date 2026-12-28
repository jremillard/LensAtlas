"""US8164678B2/embodiment-1: miniature camera lens, 4 elements, 3.54 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.54 / 3.5

ASPHERES = {  # surface: conic constant, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-2.61477, -0.00815605, 0.0561571, -0.116253, 0.0575516, 0.137884, -0.498774, 0.486175, -0.220627),
    2: (-3.11534, -0.0347923, -0.027811, -0.027985, -0.122236, -0.164778, 0.326059, 0.732553, -0.764147),
    3: (-5.072, -0.0293524, -0.121186, -0.0384044, 0.159336, -0.482238, -0.0656142, 1.86872, -1.3306),
    4: (-0.0764345, 0.00838379, -0.206108, 0.255144, -0.288716, -0.0917907, 0.256292, 0.201903, -0.216144),
    5: (2.42542, -0.0118793, -0.0219443, 0.156015, 0.0681809, -0.131291, -0.0589475, 0.126526, -0.0498378),
    6: (-3.53336, -0.00360425, -0.113685, 0.0836415, -0.0117299, 0.016793, 0.0328127, 0.0264235, -0.0312314),
    7: (-0.952712, 0.0382535, -0.10273, -0.0421468, 0.0254394, 0.0394663, -0.0177031, -0.00630499, 0.00354101),
    8: (-5.32208, -0.0240321, -0.270063, 0.271756, -0.0815005, -0.0406561, 0.0146757, 0.0120422, -0.00500734),
}  # fmt: skip

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.02265, 0.641, (1.512, 57)),  # 1: stop
    (-3.4863, 0.069, None),
    (4.7567, 0.447, (1.611, 27)),
    (1.44646, 0.586, None),
    (-3.7493, 0.842, (1.533, 55.5)),  # 5
    (-0.7445, 0.072, None),
    (20.7867, 0.43, (1.533, 55.5)),
    (0.86722, 0.6, None),
    (INF, 0.3, (1.516, 64.1)),
    (INF, 0.551, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8164678B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
