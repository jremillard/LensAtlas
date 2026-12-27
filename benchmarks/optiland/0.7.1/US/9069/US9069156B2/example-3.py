"""US9069156B2/example-3: zoom lens, 14 elements, 4.3 to 208 mm, f/2.87 to 7.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d12, d21, d23, d26
    1: (4.3, 2.87, 0.78, 34.33, 10.02, 2.9, 4.17, 9.0),
    2: (12.77, 5.0, 16.61, 13.65, 3.67, 4.34, 5.36, 17.62),
    3: (208.0, 7.07, 62.85, 0.87, -0.5, 8.82, 25.96, 8.24),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-16653.7, 1.59155e-05, 3.94905e-07, -1.02328e-08, 4.49998e-11, 9.41671e-14),
    7: (0.0511487, -8.45566e-05, 3.16949e-06, -3.44729e-08, -6.31977e-10, 1.78549e-12),
    13: (0.0142419, -1.23913e-05, -2.77736e-07, 1.13051e-08, 2.62605e-10, 0.0),
    14: (97.6358, 1.67979e-04, 1.19681e-06, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d21, d23, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (117.858, 1.0, (1.834, 37.2)),  # 1
        (51.351, 5.7, (1.43875, 94.9)),
        (-146.23, 0.18, None),
        (44.371, 3.6, (1.59282, 68.6)),
        (178.856, d5, None),  # 5
        (284.299, 0.7, (1.883, 40.8)),
        (8.452, 4.64, None),
        (-34.894, 0.5, (1.804, 46.6)),
        (28.442, 0.2, None),
        (16.926, 2.0, (1.94595, 18)),  # 10
        (87.126, d11, None),
        (INF, d12, None),  # 12: stop
        (10.061, 3.65, (1.55332, 71.7)),
        (-71.895, 2.07, None),
        (33.298, 0.5, (1.64769, 33.8)),  # 15
        (10.865, 0.18, None),
        (12.867, 0.5, (1.804, 46.6)),
        (8.112, 2.55, (1.43875, 94.9)),
        (-26.71, 0.3, None),
        (-32.714, 0.5, (1.43875, 94.9)),  # 20
        (33.396, d21, None),
        (69.528, 1.5, (1.48749, 70.2)),
        (-83.853, d23, None),
        (24.716, 2.5, (1.7495, 35.3)),
        (-36.247, 0.5, (1.94595, 18)),  # 25
        (-7074.464, d26, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9069156B2/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
print(json.dumps(out))
