"""US12571987B2/embodiment-3: camera lens, 4 elements, 18.001 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 18.001 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.229, 1.001, (1.498, 81.6)),  # 1: stop
    (-46.247, 0.148, None),
    (25.712, 0.4, (1.537, 55.7)),
    (15.826, 0.3, None),
    (15.8359, 0.4, (1.537, 55.7)),  # 5
    (11.0379, 0.145, None),
    (4.50157, 0.8, (1.644, 23.5)),
    (3.202, 1.0, None),
    (INF, 2.5, (1.518, 64.2)),
    (INF, 11.5, (1.518, 64.2)),  # 10
    (INF, 3.0, (1.518, 64.2)),
    (INF, 0.3, None),
    (INF, 0.21, (1.518, 64.2)),
    (INF, 0.297, None),
]

ASPHERES = {  # surface: K, A4, A6
    3: (23.54978475, -7.95947e-04, 2.60425e-05),
    4: (24.73861693, -1.35536e-04, -3.97628e-05),
    5: (-33.69839484, 1.1868e-03, 1.17472e-04),
    6: (-6.633497026, 1.22465e-04, 2.03323e-04),
    7: (1.386368601, -1.414292e-03, -4.50214e-04),
    8: (0.374421533, -1.05035e-03, -6.80993e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12571987B2/embodiment-3")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
