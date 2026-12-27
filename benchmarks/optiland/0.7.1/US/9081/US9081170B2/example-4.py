"""US9081170B2/example-4: zoom lens, 13 elements, 3.75 to 45 mm, f/1.8 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d18, d22, d25
    1: (3.75, 1.8, 38.81, 0.75, 21.83, 6.76, 1.6, 4.9, 4.55),
    2: (14.07, 2.75, None, 12.73, 7.34, 2.49, 5.87, 5.06, 4.39),
    3: (45.0, 3.0, None, 23.92, 2.25, 1.7, 6.65, 4.77, 4.68),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.322337, -1.29267e-04, 1.54065e-06, -1.79787e-07),
    13: (-0.189087, -8.84695e-05, 1.78953e-06, -1.40266e-08),
    14: (6.92897, 3.8531e-04, 1.84798e-06, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d18, d22, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (56.679, 0.9, (1.92286, 20.9)),  # 1
        (32.364, 3.42, (1.59282, 68.6)),
        (-1198.75, 0.18, None),
        (26.548, 2.48, (1.7725, 49.6)),
        (72.332, d5, None),  # 5
        (67.196, 0.6, (1.85135, 40.1)),
        (6.488, 3.22, None),
        (-13.939, 0.5, (1.883, 40.8)),
        (25.262, 0.4, None),
        (17.165, 1.62, (2.04731, 15.8)),  # 10
        (-1588.927, d11, None),
        (INF, d12, None),  # 12: stop
        (9.795, 3.84, (1.55332, 71.7)),
        (-22.937, 1.33, None),
        (49.982, 0.55, (1.76182, 26.5)),  # 15
        (9.853, 0.48, None),
        (12.934, 2.63, (1.59282, 68.6)),
        (-12.837, d18, None),
        (-26.886, 0.97, (1.96245, 17.2)),
        (-13.245, 0.1, None),  # 20
        (-14.627, 0.6, (1.804, 46.6)),
        (11.058, d22, None),
        (10.558, 0.5, (1.96245, 17.2)),
        (6.917, 3.29, (1.7725, 49.6)),
        (-75.991, d25, None),  # 25
        (INF, 2.0, (1.51633, 64.1)),
        (INF, 0.52, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9081170B2/example-4")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
