"""US6674582B2/example-14: microscope zoom objective, 24 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, object distance, d15, d21, d26, d32
    1: (1.0, 157.0442, 0.09132, 13.379, 0.1, 31.79069),
    2: (1.0, 157.0442, 6.20702, 7.64936, 11.87463, 19.63),
    3: (1.0, 157.0442, 17.25153, 0.35, 6.19564, 21.56384),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    27: (-0.0787, -6.9409e-05, -4.4095e-07, 3.1306e-10, -2.5936e-11),
}  # fmt: skip


def rows(d15, d21, d26, d32):
    """Radius, thickness, index."""
    return [
        (-40.6619, 3.0298, 1.6445),  # 1
        (50.71, 6.0238, 1.834),
        (-84.3099, 0.6973, None),
        (102.848, 3.4742, 1.8061),
        (37.5679, 7.7321, 1.48749),  # 5
        (-68.7541, d32, None),
        (-15.4453, 2.4369, 1.76182),
        (-11.0269, 1.5616, 1.48749),
        (27.9057, 1.5488, None),
        (-26.8697, 1.5245, 1.72151),  # 10
        (-48.9683, 2.2306, 1.48749),
        (-17.5744, d26, None),
        (21.9993, 3.3464, 1.56907),
        (-43.2308, 0.1, None),
        (20.9516, 3.6636, 1.497),  # 15
        (-23.9718, 1.7, 1.76182),
        (-636.6315, d21, None),
        (-425.3494, 2.1265, 1.80518),
        (-9.5433, 0.9987, 1.755),
        (21.4981, 1.063, None),  # 20
        (-14.1417, 0.8814, 1.755),
        (10.3482, 1.0769, 1.6516),
        (46.7467, d15, None),
        (90.2351, 5.7099, 1.43875),
        (-8.9276, 1.8, 1.834),  # 25
        (-15.2985, 0.12, None),
        (11.6431, 3.6487, 1.43875),
        (37.2729, 0.1, None),
        (13.5942, 3.5349, 1.43875),
        (39.2791, 1.6487, 1.804),  # 30
        (13.0279, 4.03, 1.43875),
        (-27.6788, 0.1, None),
        (9.8668, 3.3714, 1.497),
        (96.3863, 0.12, None),
        (5.936, 4.0296, 1.48749),  # 35
        (-15.3023, 0.95, 1.834),
        (4.6838, 1.0467, None),
        (INF, 0.17, 1.521),
        (INF, 0.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance):
    lens = Optic("US6674582B2/example-14")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (epd, distance, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), epd, distance)
    out[f"m_{position}"] = abs(value(lens.paraxial.magnification()))
print(json.dumps(out))
