"""US10816781B2/table-3: zoom lens, 16 elements, 4.43 to 346.504 mm, f/3.1 to 6.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d7, d14, d22, d25, d28, d30
    1: (4.43, 3.09863, 0.8, 61.58986, 2.80178, 11.5754, 3.60706, 1.300017),
    2: (39.179, 4.57242, 65.2982, 16.55966, 17.33563, 12.3, 2.28669, 1.300094),
    3: (346.504, 6.84974, 96.41213, 1.75, 19.5971, 27.45116, 0.4, 1.299935),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, -3.4837e-05, -3.7395e-07, 4.0089e-09),
    17: (0.0, 5.8798e-05, -3.9831e-07, 5.8745e-09),
    26: (0.0, -1.1977e-04, 1.5724e-06, -4.7608e-08),
}  # fmt: skip


def rows(d7, d14, d22, d25, d28, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (684.3944, 2.3, (1.7859, 44.1699)),  # 1
        (88.5883, 7.4292, (1.437001, 95.1004)),
        (-286.79, 0.1, None),
        (87.7854, 6.0709, (1.49782, 82.5713)),
        (4722.6942, 0.1, None),  # 5
        (94.2199, 4.7668, (1.49782, 82.5713)),
        (336.7415, d7, None),
        (179.2706, 1.0, (1.83481, 42.7334)),
        (14.6897, 5.9573, None),
        (-25.1944, 0.8, (1.744, 44.8042)),  # 10
        (17.2656, 3.4603, (1.92286, 20.8804)),
        (-64.8896, 1.2728, None),
        (-19.4404, 0.7, (1.7859, 44.1699)),
        (-82.5, d14, None),
        (INF, 0.75, None),  # 15: stop
        (12.4672, 2.6305, (1.553319, 71.6846)),
        (-59.9456, 2.3724, None),
        (25.5702, 0.999, (1.903658, 31.315)),
        (12.0, 3.2, None),
        (19.094, 0.5, (1.8044, 39.6073)),  # 20
        (14.0398, 2.8805, (1.49782, 82.5713)),
        (-24.166, d22, None),
        (93.5777, 2.2752, (1.53172, 48.7796)),
        (-24.8694, 0.5, (1.49782, 82.5713)),
        (14.9217, d25, None),  # 25
        (25.2736, 1.8147, (1.58913, 61.15)),
        (-27.44, 0.5, (1.80518, 25.4483)),
        (-65.0, d28, None),
        (INF, 0.71, (1.5168, 63.8807)),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10816781B2/table-3")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
