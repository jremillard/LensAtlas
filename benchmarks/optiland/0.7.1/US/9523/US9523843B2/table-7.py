"""US9523843B2/table-7: zoom lens, 21 elements, 18.524 to 291.217 mm, f/3.61 to 5.9. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d23, d29, d36
    1: (18.52363, 3.60558, 38.89095, 2.157, 33.8014, 3.4565, 10.5868, 39.442488),
    2: (104.52143, 5.69344, None, 53.2565, 11.3135, 11.6017, 2.4416, 71.575214),
    3: (291.21725, 5.89616, None, 76.9496, 2.0, 13.0433, 1.0, 83.101164),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.1335e-06, 4.7308e-10, -3.405e-11, 1.1662e-13),
    24: (0.0, 5.2403e-06, -2.0073e-09, 0.0, 0.0),
    30: (0.0, -1.5402e-05, 1.695e-09, 1.3449e-11, -2.0722e-13),
}  # fmt: skip


def rows(d5, d15, d23, d29, d36):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (186.5996, 2.2, (1.834, 37.17)),  # 1
        (69.089, 8.8, (1.49782, 82.56)),
        (-494.44545, 0.1, None),
        (73.40222, 6.45, (1.59319, 67.87)),
        (2016.7116, d5, None),  # 5
        (84.85, 0.1, (1.55389, 38.09)),
        (74.02192, 1.2, (1.83481, 42.72)),
        (17.09747, 6.95, None),
        (-37.9797, 1.0, (1.816, 46.63)),
        (77.67127, 0.15, None),  # 10
        (36.26557, 5.3, (1.78472, 25.68)),
        (-36.26557, 0.8, None),
        (-25.69642, 1.0, (1.816, 46.63)),
        (66.083, 2.05, (1.80809, 22.79)),
        (-666.70366, d15, None),  # 15
        (INF, 1.0, None),  # 16: stop
        (68.30727, 3.4, (1.59319, 67.87)),
        (-47.99596, 0.1, None),
        (68.52367, 2.45, (1.48749, 70.45)),
        (-136.98392, 0.1, None),  # 20
        (46.52671, 4.2, (1.48749, 70.45)),
        (-36.164, 1.0, (1.80809, 22.79)),
        (-202.95328, d23, None),
        (-55.0984, 0.2, (1.55389, 38.09)),
        (-57.24715, 0.9, (1.6968, 55.52)),  # 25
        (28.151, 2.15, (1.72825, 28.46)),
        (87.70856, 4.35, None),
        (-26.69877, 1.0, (1.72916, 54.66)),
        (-76.47707, d29, None),
        (-333.895, 4.65, (1.58913, 61.18)),  # 30
        (-24.64395, 0.1, None),
        (31.19625, 5.85, (1.48749, 70.45)),
        (-43.38887, 1.45, None),
        (-109.71645, 1.0, (1.883, 40.77)),
        (20.2992, 5.3, (1.54814, 45.79)),  # 35
        (-808.81321, d36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9523843B2/table-7")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
