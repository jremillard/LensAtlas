"""US12282143B2/example-8: zoom lens, 16 elements, 18.531 to 116.748 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d24
    1: (18.531, 4.12, 41.3, 0.999, 30.52, 1.0, 22.232),
    2: (116.748, 4.12, None, 30.583, 0.936, 12.656, 10.577),
}

ASPHERES = {  # surface: K, A4, A5, ... A20
    6: (0.0, 7.5914207e-05, 0.0, -2.1047568e-06, 0.0, 4.716253e-08, 0.0, -7.9452853e-10, 0.0, 9.3979737e-12, 0.0, -7.4143411e-14, 0.0, 3.6788539e-16, 0.0, -1.0328677e-18, 0.0, 1.2475371e-21),
    7: (0.0, 6.5937089e-05, 0.0, -7.5402317e-07, 0.0, -8.2302834e-08, 0.0, 5.9417593e-09, 0.0, -2.0044564e-10, 0.0, 3.9032141e-12, 0.0, -4.4501804e-14, 0.0, 2.7553203e-16, 0.0, -7.1506946e-19),
    15: (0.0, 1.6615693e-05, -3.0071459e-05, 1.6395175e-05, -4.0435537e-06, 2.4424386e-07, 9.0563927e-08, -1.6987639e-08, -2.4594657e-10, 3.0825553e-10, -2.3134602e-11, -7.8890684e-13, 1.629232e-13, -5.4633658e-15, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 5.508868e-05, -1.3612049e-05, 1.0037407e-05, -3.9827352e-06, 8.7572427e-07, -8.8634395e-08, -2.9615631e-09, 2.0443712e-09, -2.8806381e-10, 2.5838661e-11, -1.8603615e-12, 9.7355024e-14, -2.4345203e-15, 0.0, 0.0, 0.0, 0.0),
    25: (0.0, 2.9068802e-06, 0.0, -3.2793715e-07, 0.0, 1.0119943e-08, 0.0, -9.2595839e-11, 0.0, -1.5975117e-12, 0.0, 4.8100239e-14, 0.0, -4.783022e-16, 0.0, 2.1677266e-18, 0.0, -3.774089e-21),
    26: (0.0, 2.1307266e-05, 0.0, 2.4133051e-07, 0.0, -1.760077e-08, 0.0, 6.4460634e-10, 0.0, -1.243072e-11, 0.0, 1.3726239e-13, 0.0, -8.6354983e-16, 0.0, 2.86335e-18, 0.0, -3.8641648e-21),
}  # fmt: skip


def rows(d5, d13, d19, d24):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (75.26774, 1.65, (1.92286, 20.89)),  # 1
        (47.71018, 8.18, (1.59283, 68.63)),
        (648.62283, 0.11, None),
        (44.17164, 4.892, (1.77535, 50.3)),
        (121.12035, d5, None),  # 5
        (294.54691, 1.2, (1.8061, 40.73)),
        (12.38506, 5.947, None),
        (-26.50151, 0.65, (1.77535, 50.3)),
        (53.60574, 0.12, None),
        (32.21829, 3.89, (1.84666, 23.79)),  # 10
        (-32.21829, 0.642, None),
        (-21.14661, 0.6, (1.88299, 40.78)),
        (-54.0906, d13, None),
        (INF, 1.2, None),  # 14: stop
        (20.74848, 4.735, (1.497, 81.54)),  # 15
        (-50.53783, 1.404, None),
        (31.21623, 0.8, (1.91082, 35.25)),
        (14.16167, 6.505, (1.53775, 74.7)),
        (-22.62331, d19, None),
        (-40.98369, 0.741, (1.51633, 64.14)),  # 20
        (-49.91589, 1.0, None),
        (-75.30507, 1.929, (1.902, 25.26)),
        (-19.55329, 0.61, (1.78799, 47.47)),
        (25.97864, d24, None),
        (-208.33408, 5.747, (1.58313, 59.46)),  # 25
        (-16.60213, 0.3, None),
        (-21.78026, 1.064, (2.00069, 25.43)),
        (-76.35389, 0.999, None),
        (157.47712, 4.4, (1.53172, 48.85)),
        (-37.77246, 12.906, None),  # 30
        (INF, 2.85, (1.51633, 64.14)),
        (INF, 9.974, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12282143B2/example-8")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
