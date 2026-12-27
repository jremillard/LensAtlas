"""US12504608B2/example-1: zoom lens, 9 elements, 15.36 to 43.1 mm, f/3.6 to 6.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d4, d12, d14, d16
    1: (15.36, 3.6, 27.55, 1.0, 8.81, 1.2),
    2: (29.82, 5.1, 8.81, 2.08, 7.73, 12.44),
    3: (43.1, 6.44, 2.88, 2.5, 7.31, 23.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, -1.60955e-05, 9.84373e-09, -4.92746e-09, 0.0, 0.0),
    15: (0.0, -8.27348e-04, 3.81277e-06, -1.90156e-07, 0.0, 0.0),
    16: (0.0, -6.32281e-04, 5.39691e-06, -1.06321e-07, 5.46165e-10, 2.8729e-12),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (-221.703, 1.5, (1.72916, 54.7)),  # 1
        (16.954, 6.4, None),
        (19.0, 2.25, (1.86966, 20)),
        (23.218, d4, None),
        (81.919, 1.76, (1.48749, 70.2)),  # 5
        (-38.105, 0.8, None),
        (14.108, 2.23, (1.7725, 49.6)),
        (-2156.21, 0.8, (1.84666, 23.9)),
        (26.439, 2.79, None),
        (INF, 1.58, None),  # 10: stop
        (18.076, 1.51, (1.52996, 55.8)),
        (46.213, d12, None),
        (118.68, 0.69, (1.6398, 34.5)),
        (23.627, d14, None),
        (-59.048, 1.8, (1.52996, 55.8)),  # 15
        (531.466, d16, None),
        (-49.248, 3.24, (1.63854, 55.4)),
        (-24.671, 9.14, None),
        (INF, 1.24, (1.51633, 64.1)),
        (INF, 0.5, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12504608B2/example-1")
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
print(json.dumps(out))
