"""US7609456B2/embodiment-1: zoom lens, 11 elements, 18.5 to 68.02 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d3, d9, d14, d19; F/4 is assumed, no result depends on it
    1: (18.5, 4.0, 2.5, 26.88, 8.02, 39.452571),
    2: (34.87, 4.0, 19.0, 11.5, 4.8, 56.34146),
    3: (68.02, 4.0, 45.66, 3.5, 3.13, 75.019964),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, -9.0398e-06, 0.0, 0.0),
    16: (0.0, 6.4536e-05, 3.7474e-07, -1.7095e-09),
}  # fmt: skip


def rows(d3, d9, d14, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (85.488, 2.0, (1.80518, 25.4)),  # 1: stop
        (55.977, 6.36, (1.6968, 55.5)),
        (678.47, d3, None),
        (51.189, 1.4, (1.7725, 49.6)),
        (15.487, 5.37, None),  # 5
        (-256.735, 1.3, (1.7725, 49.6)),
        (17.057, 2.03, None),
        (18.51, 4.68, (1.84666, 23.8)),
        (46.571, d9, None),
        (24.526, 2.58, (1.48749, 70.2)),  # 10
        (-76.618, 2.32, None),
        (19.014, 2.8, (1.48749, 70.2)),
        (-44.479, 1.0, (1.744, 44.8)),
        (35.612, d14, None),
        (-35.677, 2.0, (1.52538, 56.3)),  # 15
        (-33.862, 0.91, None),
        (-27.811, 5.95, (1.48749, 70.2)),
        (-10.81, 1.2, (1.80518, 25.4)),
        (-13.633, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7609456B2/embodiment-1")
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
