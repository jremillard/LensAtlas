"""US10031318B2/embodiment-1: miniature camera lens, 6 elements, 5.06 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.06 / 2.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.02, 0.663, (1.545, 56.1)),  # 1
    (22.678, 0.0, None),
    (INF, 0.116, None),  # 3: stop
    (13.094, 0.254, (1.66, 20.4)),
    (4.195, 0.341, None),  # 5
    (-273.086, 0.785, (1.545, 56.1)),
    (-19.931, 0.23, None),
    (13.808, 0.543, (1.583, 30.2)),
    (6.892, 0.329, None),
    (3.307, 0.752, (1.545, 56.1)),  # 10
    (26.202, 0.483, None),
    (5.618, 0.456, (1.515, 56.5)),
    (1.599, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.366, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.38402, -9.648e-03, 2.7216e-03, -9.4103e-03, 8.3003e-04, 2.5702e-03, -2.3252e-03, 0.0),
    2: (-54.457, -4.8961e-02, 5.5704e-02, -2.8687e-02, -2.3022e-02, 3.0643e-02, -1.0832e-02, 0.0),
    4: (-88.11, -8.8145e-02, 1.6376e-01, -1.4101e-01, 6.8853e-02, -6.6365e-03, -4.4649e-03, 0.0),
    5: (-58.867, 2.8348e-02, -7.7801e-03, 6.3072e-02, -8.8767e-02, 6.5007e-02, -1.5253e-02, 0.0),
    6: (-90.0, -6.2133e-02, 2.146e-02, -5.3084e-02, 6.7226e-02, -4.9817e-02, 1.9281e-02, 0.0),
    7: (-27.917, -6.6428e-02, 2.0591e-02, -1.7208e-02, -6.5788e-03, 1.6887e-02, -8.9705e-03, 1.7443e-03),
    8: (24.969, -8.4379e-02, 6.3894e-02, -4.36e-02, 1.0566e-02, 1.3831e-03, -9.1877e-04, 0.0),
    9: (1.4162, -1.0525e-01, 5.5216e-02, -1.0736e-02, -7.4316e-03, 5.8917e-03, -1.5999e-03, 1.5782e-04),
    10: (-13.646, 1.5337e-03, -3.7896e-02, 2.2466e-02, -9.9302e-03, 2.5767e-03, -3.6527e-04, 2.4668e-05),
    11: (78.255, 4.7175e-02, -3.9651e-02, 1.4317e-02, -3.596e-03, 5.7999e-04, -5.0047e-05, 1.7196e-06),
    12: (0.92422, -1.8348e-01, 7.8443e-02, -2.3055e-02, 4.631e-03, -5.6546e-04, 3.7199e-05, -1.012e-06),
    13: (-6.1373, -8.9385e-02, 3.4708e-02, -9.8587e-03, 1.7775e-03, -1.8981e-04, 1.0874e-05, -2.5772e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10031318B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
