"""US12566313B2/embodiment-4: wide-angle lens, 3 elements, 0.771 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 0.771 / 2.5
HALF_FIELD = 62.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.982, None),  # 1: stop
    (2.817, 0.547, (1.5444, 55.82)),
    (0.456, 0.384, None),
    (1.489, 0.725, (1.6773, 19.39)),
    (7.39, 0.331, None),  # 5
    (3.107, 1.085, (1.5444, 55.82)),
    (-0.632, 0.777, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.401, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-79.521, 3.1642e-01, -1.0367e+00, 1.6241e+00, -1.3409e+00, 4.5526e-01, 2.6384e-03, 9.5749e-04, -1.913e-03, -5.7143e-03),
    3: (-2.8714, 2.4771e-01, 4.5355e-01, -3.7025e-01, -5.0165e-01, 2.8896e-01, -2.6637e-04, 4.1923e-03, -3.9052e-03, -1.8414e-04),
    4: (-0.87358, 9.7879e-02, 1.1917e-02, -1.7923e-02, -9.9673e-03, -8.5779e-03, -5.6573e-03, -6.684e-03, -5.8814e-04, -9.1873e-03),
    5: (195.47, 3.7189e-02, -1.0342e-02, -8.1333e-03, -5.5362e-03, 8.4194e-04, 3.6169e-03, 2.6916e-03, 4.4047e-03, -5.425e-03),
    6: (5.1312, 1.2085e-02, -6.0304e-03, -4.7044e-03, -4.5962e-03, -9.7519e-04, -3.1754e-03, 1.1604e-02, 1.9014e-02, 3.5973e-02),
    7: (-1.92892, 8.2077e-02, 1.3138e-03, 1.8646e-03, 4.0452e-03, 1.1975e-02, 1.2122e-02, -1.3855e-03, -1.0209e-02, -1.3547e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12566313B2/embodiment-4")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
