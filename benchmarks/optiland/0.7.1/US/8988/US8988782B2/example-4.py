"""US8988782B2/example-4: zoom lens, 8 elements, 3.69 to 20.85 mm, f/2.88 to 6.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (3.69, 2.88, 41.81, 16.64, 0.87, 1.89, 4.22),
    2: (12.04, 4.48, 17.84, 2.37, 8.92, 3.22, 4.45),
    3: (20.85, 6.08, 10.53, 0.6, 10.26, 12.85, 3.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (20849.6, -1.36872e-04, 3.58016e-06, -5.57912e-08, 2.37919e-10),
    2: (-1.74447, 9.63363e-04, -1.28242e-05, 3.11214e-07, -6.95945e-09),
    6: (-0.252276, -2.2413e-04, -1.53251e-05, 1.94828e-06, -2.43788e-07),
    7: (26221.5, 4.53235e-04, -6.79749e-06, 9.66736e-07, -2.65055e-07),
    12: (0.126999, -9.26091e-05, -3.15778e-05, 1.44876e-06, -1.26044e-07),
    17: (12.4912, 3.41144e-04, -1.25519e-05, 6.48852e-07, -1.20994e-08),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (1153.289, 0.7, (1.85135, 40.1)),  # 1
        (4.688, 2.44, None),
        (10.163, 1.4, (2.14352, 17.8)),
        (18.231, d4, None),
        (INF, -0.3, None),  # 5
        (6.745, 1.82, (1.83441, 37.3)),
        (-631.314, 0.2, None),
        (7.195, 0.89, (1.497, 81.5)),
        (25.253, 0.4, (1.92286, 20.9)),
        (4.94, 1.02, None),  # 10
        (-26.424, 0.91, (1.55332, 71.7)),
        (-6.003, 0.5, None),
        (INF, d13, None),  # 13: stop
        (31.422, 0.7, (1.48749, 70.2)),
        (11.445, d15, None),  # 15
        (19.056, 1.58, (1.58313, 59.4)),
        (-27.458, d17, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.15, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8988782B2/example-4")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
