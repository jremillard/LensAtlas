"""US7489449B2/table-13: zoom lens, 11 elements, 16.73 to 26.68 mm, f/2.2 to 2.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d9, d11, d13, d21, d23
    1: (16.73, 2.2, 22.93, 17.32, 0.71, 34.8, 0.517919),
    2: (21.14, 2.4, 13.24, 16.54, 2.46, 39.58, 0.427974),
    3: (26.68, 2.61, 6.43, 13.29, 4.98, 44.62, 0.289286),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    14: (-1.0, -4.4478601e-05, -9.7193332e-05, -2.6444047e-06, 3.2732874e-07, 3.6625704e-08, 6.0488636e-10, -2.9767725e-10, -4.9838346e-11, -4.2017525e-12, -3.8320057e-14, 5.6929325e-14, 1.0543505e-14, 8.3823551e-16, -1.7488501e-16),
    15: (-1.0, -2.1031638e-05, -6.4551011e-05, 1.6273821e-06, 2.2105015e-07, 9.9824025e-10, -1.1922713e-09, -1.2686129e-10, 4.3099126e-12, -6.0208214e-13, 1.9563944e-13, 1.1290245e-14, -2.985645e-15, -1.1153269e-15, 1.406152e-16),
}  # fmt: skip


def rows(d9, d11, d13, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (64.818, 4.97, (1.62041, 60.3)),  # 1: stop
        (240.522, 0.5, None),
        (42.703, 1.8, (1.83481, 42.7)),
        (21.051, 5.5, None),
        (98.722, 1.6, (1.83481, 42.7)),  # 5
        (24.578, 3.76, None),
        (176.551, 4.13, (1.84666, 23.8)),
        (-55.759, 1.5, (1.62041, 60.3)),
        (42.887, d9, None),
        (31.362, 5.46, (1.54814, 45.8)),  # 10
        (-115.417, d11, None),
        (23.819, 4.62, (1.48749, 70.4)),
        (-58.841, d13, None),
        (180.55, 1.2, (1.68893, 31.1)),
        (21.503, 3.69, None),  # 15
        (-17.877, 1.2, (1.84666, 23.8)),
        (161.703, 0.2, None),
        (483.023, 3.94, (1.72916, 54.7)),
        (-22.008, 0.2, None),
        (256.392, 4.63, (1.6727, 32.2)),  # 20
        (-21.801, d21, None),
        (INF, 1.05, (1.50847, 61.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7489449B2/table-13")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
