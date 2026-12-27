"""US9667847B2/embodiment-3: miniature camera lens, 4 elements, 3.83 mm, f/2.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.83 / 2.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.387, None),  # 1: stop
    (1.193, 0.745, (1.514, 56.8)),
    (-5.456, 0.078, None),
    (3.171, 0.27, (1.65, 21.5)),
    (1.095, 0.994, None),  # 5
    (-10.422, 0.632, (1.65, 21.5)),
    (-2.741, 0.237, None),
    (-1.708, 0.28, (1.514, 56.8)),
    (-100.0, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.122, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.4145, 1.6252e-01, 1.9596e-02, -1.5353e-01, 3.1381e-01, -2.5702e-01, 6.4895e-02),
    3: (-8.5216, 1.7049e-02, 1.9898e-01, -6.5993e-01, 1.1023e+00, -1.0246e+00, 3.8561e-01),
    4: (-46.303, -8.6761e-02, 2.5866e-01, -4.6286e-01, 3.9794e-01, 9.0985e-02, -2.5881e-01),
    5: (-1.8036, -1.3472e-01, 3.347e-01, 1.5782e+00, -8.2055e+00, 1.7371e+01, -1.2467e+01),
    6: (-1.2483, -1.4866e-01, -6.2521e-02, -7.2059e-01, 2.4124e+00, -4.0077e+00, 2.4866e+00),
    7: (2.6979, 6.3409e-02, -2.597e-01, -2.3611e-01, 1.2789e+00, -1.5191e+00, 6.0842e-01),
    8: (0.867, 3.1216e-01, -9.6284e-01, 9.029e-01, 4.8141e-01, -1.2385e+00, 5.2527e-01),
    9: (-50.0, 7.6957e-02, -6.6091e-01, 9.4518e-01, -6.9735e-01, 2.553e-01, -3.9932e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9667847B2/embodiment-3")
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
# From surface 9, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[8:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
