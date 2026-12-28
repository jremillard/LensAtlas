"""US11662560B2/example-5: zoom lens, 7 elements, 18.53 to 43.65 mm, f/4.56 to 6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d11, d15
    1: (18.53, 4.56, 33.79, 31.48, 1.56, 29.46),
    2: (27.0, 5.23, 26.84, 15.36, 1.59, 36.42),
    3: (43.65, 6.5, 17.38, 1.5, 1.93, 48.75),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.24978e-04, 2.71294e-07, 1.41979e-09, -9.72356e-12),
    4: (0.0, -1.37193e-04, 3.71703e-07, 7.25801e-10, -7.69387e-12),
    14: (0.0, 4.49135e-05, 1.5468e-06, -2.3502e-08, 2.91319e-10),
    15: (0.0, 7.57248e-05, 1.14052e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (48.059, 1.0, (1.63854, 55.4)),  # 1
        (14.114, 7.33, None),
        (-1000.0, 1.7, (1.5311, 55.9)),
        (51.376, 0.4, None),
        (49.503, 1.99, (1.84666, 23.8)),  # 5
        (177.062, d6, None),
        (127.256, 1.73, (1.6779, 55.3)),
        (-47.359, 1.0, None),
        (INF, 1.5, None),  # 9: stop
        (17.235, 2.61, (1.804, 46.6)),  # 10
        (358.823, d11, None),
        (-117.524, 0.7, (1.84666, 23.8)),
        (21.736, 7.12, None),
        (-221.529, 2.41, (1.5311, 55.9)),
        (-28.819, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11662560B2/example-5")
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
