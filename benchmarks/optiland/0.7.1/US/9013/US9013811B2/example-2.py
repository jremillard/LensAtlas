"""US9013811B2/example-2: miniature camera lens, 4 elements, 6.618 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.618 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.2857, 1.972, (1.48749, 70.23)),  # 1
    (2.7714, 1.001, None),
    (INF, 2.372, None),  # 3: stop
    (6.0035, 1.944, (1.7725, 49.6)),
    (-12.3259, 0.756, None),  # 5
    (46.845, 0.6, (1.6336, 23.59)),
    (3.8759, 0.269, None),
    (5.5625, 1.803, (1.53391, 55.96)),
    (-7.3751, 6.657, None),
    (INF, 0.5, (1.5168, 64.2)),  # 10
    (INF, 0.5, None),
    (INF, 0.0, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    4: (-0.7803220359, 9.290544304e-05, 5.440577575e-05, 2.907105884e-05, 1.786103479e-05, 1.44051026e-05, -2.94729361e-07, -3.561012953e-06, 8.00636984e-07),
    5: (0.361211787, -3.678886793e-04, -1.504353683e-04, -7.063452769e-05, -2.606767329e-05, -5.513357923e-06, 3.198433831e-06, 5.204776477e-06, -1.712187847e-06),
    6: (6.644015446, 3.239453605e-03, -2.475272182e-03, -4.988083981e-05, -6.229346414e-04, -4.864392569e-04, 3.906081366e-05, 3.344460658e-04, -9.879670687e-05),
    7: (-1.016787447, 1.769018421e-02, 3.105698654e-03, -3.073348234e-03, -1.729071335e-03, -1.166062041e-03, 2.681106833e-04, 6.374428212e-04, -1.88783249e-04),
    8: (-4.476505607, 2.022626983e-02, 5.177164279e-03, -4.399676764e-04, -1.581158893e-03, -1.27551646e-04, -6.950005501e-04, 6.883862747e-04, -1.419354128e-04),
    9: (-6.627672447, 4.518156438e-03, 7.67952107e-04, -5.128820438e-04, 4.546865685e-04, 2.291539248e-04, -9.480460588e-05, -1.81438364e-07, 4.938157125e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9013811B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
