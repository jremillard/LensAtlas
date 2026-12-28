"""US8934176B2/example-11: zoom lens, 10 elements, 6.9 to 12.61 mm, f/3.62 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d6, d19
    1: (6.9, 3.62, 49.415, 11.9986, 14.666247),
    2: (9.5, 4.52, 39.805, 5.7487, 19.257633),
    3: (12.61, 5.77, 31.985, 1.6581, 24.749446),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (10.2695, 6.5208e-08, 4.5111e-09, 0.0),
    2: (-1.6591, 0.0, 0.0, 0.0),
    4: (1.738, 1.5432e-04, 3.8186e-07, 0.0),
    19: (-22.6774, -1.3542e-04, 5.0739e-06, -6.228e-08),
}  # fmt: skip


def rows(d6, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (65.6582, 1.8, (1.76802, 49.23)),  # 1
        (11.1606, 10.6, None),
        (-41.8065, 3.2, (1.76802, 49.23)),
        (17.5136, 3.8, None),
        (14.4408, 2.3, (1.92286, 20.88)),  # 5
        (23.094, d6, None),
        (13.219, 1.5, (1.755, 52.32)),
        (37.929, 1.6, None),
        (INF, 1.5, None),  # 9: stop
        (21.6826, 6.5, (1.49782, 82.56)),  # 10
        (-9.3713, 1.0, (1.883, 40.77)),
        (-50.0183, 1.42, None),
        (11.9486, 1.2, (1.90366, 31.31)),
        (7.9899, 2.5, (1.49782, 82.56)),
        (-409.7597, 1.25, None),  # 15
        (-5817.7134, 1.8, (1.49782, 82.56)),
        (-17.31, 0.4, None),
        (-13.7854, 1.2, (1.76802, 49.23)),
        (-21.3255, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8934176B2/example-11")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
