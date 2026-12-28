"""US9086560B2/example-4: zoom lens, 15 elements, 15.71 to 23.59 mm, f/2.09 to 2.34. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d9, d11, d16, d20, d25, d31
    1: (15.71, 2.09, 39.7, 41.15, 2.01, 1.5, 4.62, 1.0, 7.112659),
    2: (19.44, 2.22, 33.9, 20.33, 8.23, 5.01, 4.7, 12.0, 7.015351),
    3: (23.59, 2.34, 29.0, 5.0, 9.1, 9.14, 3.48, 23.56, 6.901043),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 7.46642e-06, -5.68504e-09, 6.27502e-12, -4.07337e-15, 1.54366e-18),
    3: (0.0, -5.42242e-06, 5.41037e-09, -1.21441e-12, -6.57542e-15, 6.9751e-18),
}  # fmt: skip


def rows(d9, d11, d16, d20, d25, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (487.289, 3.0, (1.51633, 64.1)),  # 1
        (53.083, 13.56, None),
        (180.128, 3.0, (1.772499, 49.6)),
        (28.487, 15.67, None),
        (-35.121, 1.8, (1.496999, 81.5)),  # 5
        (94.929, 5.75, None),
        (176.927, 1.9, (1.92286, 18.9)),
        (86.983, 8.6, (1.720467, 34.7)),
        (-49.721, d9, None),
        (86.153, 3.3, (1.548141, 45.8)),  # 10
        (681.902, d11, None),
        (78.901, 4.1, (1.698947, 30.1)),
        (-325.809, 23.95, None),
        (-169.695, 4.7, (1.51633, 64.1)),
        (-22.591, 4.9, (1.882997, 40.8)),  # 15
        (-33.429, d16, None),
        (INF, 0.6, None),  # 17: stop
        (-77.986, 1.1, (1.850259, 32.3)),
        (23.542, 5.9, (1.51633, 64.1)),
        (-40.72, d20, None),  # 20
        (-21.824, 1.3, (1.850259, 32.3)),
        (100.083, 6.9, (1.51633, 64.1)),
        (-27.766, 1.71, None),
        (226.799, 10.5, (1.43875, 94.9)),
        (-28.98, d25, None),  # 25
        (77.314, 5.3, (1.808095, 22.8)),
        (-302.74, 2.75, None),
        (INF, 30.02, (1.51633, 64.1)),
        (INF, 7.82, (1.51633, 64.1)),
        (INF, 19.5, (1.805182, 25.4)),  # 30
        (INF, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9086560B2/example-4")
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
