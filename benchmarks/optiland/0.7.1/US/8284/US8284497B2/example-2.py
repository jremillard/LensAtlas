"""US8284497B2/example-2: zoom lens, 9 elements, 5.12 to 34.14 mm, f/3.81 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d16, d18, d22
    1: (5.12, 3.81, 39.75, 0.5, 10.07233, 1.87611, 3.47365, 0.400016),
    2: (13.2, 5.32, None, 6.63846, 4.6058, 6.89114, 3.83074, 0.399981),
    3: (34.14, 5.8, None, 14.51775, 0.87827, 8.85759, 3.27292, 0.399893),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 5.8106e-06, -4.7675e-09, 0.0, 0.0),
    6: (0.0, -2.8854e-03, 2.7717e-04, -1.0883e-05, 1.68e-07),
    7: (0.3958, -3.2328e-03, 3.2938e-04, -1.3878e-05, 2.2969e-07),
    11: (-0.4723, -1.4338e-03, -4.9969e-05, 0.0, 0.0),
    12: (0.9631, 5.5029e-04, -4.628e-05, 0.0, 0.0),
    17: (0.0, 3.1014e-04, 1.08e-05, -6.6395e-07, 1.6747e-08),
}  # fmt: skip


def rows(d3, d9, d16, d18, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (21.0917, 0.8, (1.94595, 17.98)),  # 1
        (13.9621, 3.9, (1.85135, 40.1)),
        (150.3336, d3, None),
        (40.6354, 0.8, (1.883, 40.77)),
        (5.77, 2.4, None),  # 5
        (-300.0, 0.7, (1.85135, 40.04)),
        (7.3195, 0.55, None),
        (8.7057, 1.4, (1.94595, 17.98)),
        (36.469, d9, None),
        (INF, 0.3, None),  # 10: stop
        (4.9498, 2.0, (1.49589, 82.24)),
        (-7.7441, 0.45, None),
        (5.6138, 1.4, (1.7725, 49.61)),
        (-4336.0606, 0.45, (1.90366, 31.27)),
        (3.2337, 0.6, None),  # 15
        (INF, d16, None),
        (20.0538, 2.5, (1.53113, 55.73)),
        (-17.4087, d18, None),
        (INF, 0.21, (1.5168, 64.12)),
        (INF, 0.39, None),  # 20
        (INF, 0.5, (1.5168, 64.12)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8284497B2/example-2")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
