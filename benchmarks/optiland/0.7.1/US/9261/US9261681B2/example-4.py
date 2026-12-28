"""US9261681B2/example-4: zoom lens, 8 elements, 2.99 to 16.99 mm, f/2.88 to 6.08. Optiland 0.7.1.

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
    1: (2.99, 2.88, 47.82, 16.19, 0.98, 1.43, 3.4),
    2: (10.41, 4.48, 20.42, 2.23, 7.41, 5.72, 2.79),
    3: (16.99, 6.08, 12.85, 1.11, 0.88, 23.61, 1.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (38643.7, -1.33554e-04, 3.44942e-06, -4.47109e-08, 1.96455e-10),
    2: (-1.69812, 1.02927e-03, -1.96651e-05, 4.59765e-07, -6.47461e-09),
    6: (-0.462797, -2.35353e-04, -2.00046e-05, 8.72034e-07, -2.05809e-07),
    7: (-43658.1, 3.56471e-04, -1.23589e-05, 1.47315e-08, -2.78856e-07),
    12: (-0.0499141, -1.25999e-04, -3.96474e-05, 2.04194e-07, 5.54155e-09),
    17: (-11.8736, 7.3777e-04, -4.66081e-05, 1.3996e-06, -1.10818e-08),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (-1608.768, 0.7, (1.85135, 40.1)),  # 1
        (4.359, 2.7, None),
        (10.245, 1.65, (2.14352, 17.8)),
        (18.593, d4, None),
        (INF, -0.3, None),  # 5
        (6.746, 1.82, (1.83441, 37.3)),
        (-1172.466, 0.2, None),
        (7.147, 0.85, (1.497, 81.5)),
        (22.087, 0.4, (1.92286, 20.9)),
        (4.879, 0.93, None),  # 10
        (-31.266, 1.21, (1.55332, 71.7)),
        (-5.89, 0.5, None),
        (INF, d13, None),  # 13: stop
        (19.517, 0.7, (1.48749, 70.2)),
        (11.527, d15, None),  # 15
        (18.771, 1.52, (1.58313, 59.4)),
        (-19.03, d17, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.3, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9261681B2/example-4")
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
