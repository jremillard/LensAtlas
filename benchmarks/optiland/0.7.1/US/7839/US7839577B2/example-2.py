"""US7839577B2/example-2: zoom lens, 16 elements, 18.4 to 102 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15  # not given in the patent

POSITIONS = {  # focal length, F-number, d5, d14, d20, d23, d28; F/4 is assumed, no result depends on it
    1: (18.4, 4.0, 2.311, 26.102, 2.229, 14.821, 38.501231),
    2: (57.9, 4.0, 28.682, 7.93, 7.652, 9.399, 57.178532),
    3: (102.0, 4.0, 42.454, 3.009, 9.49, 7.56, 64.6399),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.8664, 9.451e-06, -2.9267e-08, 6.5596e-11, -7.6576e-14),
}  # fmt: skip


def rows(d5, d14, d20, d23, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (141.6802, 1.8, 1.84666),  # 1
        (68.1439, 6.4, 1.603112),
        (-10706.077, 0.1, None),
        (59.5915, 4.4, 1.696797),
        (197.1533, d5, None),  # 5
        (208.8051, 0.2, 1.55389),
        (138.7145, 1.2, 1.834807),
        (14.0334, 5.968, None),
        (-103.8829, 1.0, 1.834807),
        (30.7134, 0.3, None),  # 10
        (23.1806, 5.4, 1.84666),
        (-52.0011, 0.402, None),
        (-37.9623, 1.0, 1.834807),
        (234.4892, d14, None),
        (INF, 0.4, None),  # 15: stop
        (27.4176, 0.8, 1.84666),
        (16.5023, 3.6, 1.49782),
        (-35.1294, 0.2, None),
        (29.3619, 2.0, 1.670029),
        (146.7659, d20, None),  # 20
        (-47.7153, 0.8, 1.696797),
        (13.761, 2.2, 1.85026),
        (34.5975, d23, None),
        (-185.952, 3.6, 1.5168),
        (-22.8194, 0.2, None),  # 25
        (51.1331, 6.5, 1.48749),
        (-17.762, 1.2, 1.85026),
        (-61.6347, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7839577B2/example-2")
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
            material=IdealMaterial(glass) if glass else "air",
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
