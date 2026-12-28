"""US8208205B2/embodiment-5: zoom lens, 6 elements, 6.45 to 18.38 mm, f/3.47 to 5.76. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13
    1: (6.45, 3.47, 31.03, 12.65, 8.47, 0.770499),
    2: (12.42, 4.61, 17.35, 3.48, 12.75, 0.784112),
    3: (18.38, 5.76, 11.92, 0.26, 17.04, 0.793842),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.299139, -2.09906e-04, -1.14452e-06, -4.24186e-08, -1.01305e-09),
    6: (-0.0354293, 2.52651e-04, 3.28482e-05, 3.35529e-06, -1.99174e-09),
    7: (0.0, 2.05945e-03, 0.0, 0.0, 0.0),
    9: (-0.663664, 1.38879e-03, 1.27948e-04, 1.06421e-05, 1.79907e-06),
}  # fmt: skip


def rows(d5, d11, d13):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (-37.703, 0.6, (1.919, 35.8)),  # 1
        (7.285, 0.17, (1.52421, 51.4)),
        (7.285, 1.35, None),
        (11.616, 1.3, (2.0196, 21.5)),
        (40.523, d5, None),  # 5
        (4.821, 1.9, (1.80139, 45.5)),  # 6: stop
        (-19.121, 0.11, None),
        (-177.727, 0.9, (1.84666, 23.8)),
        (5.422, 0.77, None),
        (-7.222, 0.7, (1.59201, 67)),  # 10
        (-5.131, d11, None),
        (INF, 1.94, (1.51633, 64.1)),
        (INF, d13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8208205B2/embodiment-5")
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
