"""US9261687B2/example-3: zoom lens, 6 elements, 10 to 11.98 mm, f/2.41 to 2.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d6, d12, d14
    1: (10.0, 2.41, 23.226, 5.511, 10.948, 0.42138),
    2: (10.99, 2.53, 20.416, 5.986, 11.567, 0.405589),
    3: (11.98, 2.67, 18.025, 6.369, 12.229, 0.38917),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.0, 2.365286e-04, -6.215302e-07, 1.453875e-09, 8.570871e-13),
    2: (1.0, 2.417881e-04, -4.888696e-07, 1.692131e-10, 6.879883e-12),
}  # fmt: skip


def rows(d4, d6, d12, d14):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (-17.988, 2.733, (1.49023, 57.45)),  # 1: stop
        (-17.988, 0.217, None),
        (864.373, 1.093, (1.60311, 60.64)),
        (12.589, d4, None),
        (16.807, 3.276, (1.72916, 54.68)),  # 5
        (-413.092, d6, None),
        (10.989, 3.417, (1.7725, 49.6)),
        (40.339, 0.652, None),
        (-29.099, 1.601, (1.80518, 25.42)),
        (8.193, 0.654, None),  # 10
        (15.33, 3.416, (1.7725, 49.6)),
        (-18.347, d12, None),
        (INF, 0.717, (1.51633, 64.14)),
        (INF, d14, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9261687B2/example-3")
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
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
print(json.dumps(out))
