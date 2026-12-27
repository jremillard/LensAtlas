"""US12282143B2/example-3: zoom lens, 15 elements, 18.551 to 116.871 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d22
    1: (18.551, 4.12, 41.9, 1.0, 30.061, 1.0, 16.854),
    2: (116.871, 4.12, None, 34.101, 6.284, 6.068, 22.906),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    6: (-660.85059, 0.0, 7.2872012e-05, 0.0, -2.1105188e-06, 0.0, 4.731966e-08, 0.0, -7.9513628e-10, 0.0, 9.393489e-12, 0.0, -7.4102362e-14, 0.0, 3.6783833e-16, 0.0, -1.0327838e-18, 0.0, 1.2461383e-21),
    7: (-0.07367081, 0.0, 6.1719315e-05, 0.0, -8.3593592e-07, 0.0, -8.0795717e-08, 0.0, 5.9315217e-09, 0.0, -2.005024e-10, 0.0, 3.9039118e-12, 0.0, -4.4501804e-14, 0.0, 2.7553203e-16, 0.0, -7.1506946e-19),
    15: (0.4902677, 6.5568985e-06, -2.5280759e-06, -2.9141071e-05, 1.6276276e-05, -4.0392473e-06, 2.4477623e-07, 9.0464664e-08, -1.6990822e-08, -2.4534913e-10, 3.0825088e-10, -2.3134201e-11, -7.8884947e-13, 1.6292002e-13, -5.4632706e-15, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 0.0, 5.3950544e-05, -1.3977719e-05, 1.0144728e-05, -3.982888e-06, 8.7491995e-07, -8.8643972e-08, -2.9596556e-09, 2.0443076e-09, -2.8803981e-10, 2.5839721e-11, -1.8603752e-12, 9.7346637e-14, -2.4344642e-15, 0.0, 0.0, 0.0, 0.0),
    23: (201.81345, 0.0, 1.2055559e-05, 0.0, -2.4932466e-07, 0.0, 9.6772831e-09, 0.0, -9.2421978e-11, 0.0, -1.5910064e-12, 0.0, 4.8091291e-14, 0.0, -4.7819912e-16, 0.0, 2.1682041e-18, 0.0, -3.7741189e-21),
    24: (0.0322718, 0.0, 2.5731846e-05, 0.0, 2.5215915e-07, 0.0, -1.740999e-08, 0.0, 6.4158879e-10, 0.0, -1.2426583e-11, 0.0, 1.3729067e-13, 0.0, -8.6371114e-16, 0.0, 2.8638107e-18, 0.0, -3.8577185e-21),
}  # fmt: skip


def rows(d5, d13, d19, d22):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (92.61294, 3.262, (1.92286, 20.88)),  # 1
        (53.65124, 7.313, (1.59283, 68.63)),
        (4517.09061, 0.121, None),
        (44.81512, 4.784, (1.77535, 50.3)),
        (128.01894, d5, None),  # 5
        (213.6527, 1.145, (1.8061, 40.73)),
        (12.7017, 5.806, None),
        (-26.88522, 1.303, (1.77535, 50.3)),
        (51.63385, 0.307, None),
        (31.91637, 4.828, (1.84666, 23.79)),  # 10
        (-31.56902, 0.542, None),
        (-22.33953, 0.601, (1.883, 40.76)),
        (-76.65821, d13, None),
        (INF, 0.632, None),  # 14: stop
        (18.68637, 4.781, (1.4971, 81.56)),  # 15
        (-49.223, 0.744, None),
        (30.00604, 1.733, (1.91082, 35.25)),
        (12.98634, 6.562, (1.53775, 74.7)),
        (-23.94321, d19, None),
        (-79.12291, 1.948, (1.88123, 27.53)),  # 20
        (-18.60817, 2.329, (1.78004, 50)),
        (23.5452, d22, None),
        (-190.07943, 5.947, (1.58313, 59.46)),
        (-16.98048, 0.725, None),
        (-20.02018, 0.8, (2.00069, 25.43)),  # 25
        (-52.08684, 4.861, None),
        (-167.96355, 4.754, (1.53172, 48.85)),
        (-29.78891, 15.0, None),
        (INF, 2.85, (1.51633, 64.14)),
        (INF, 4.735, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12282143B2/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
