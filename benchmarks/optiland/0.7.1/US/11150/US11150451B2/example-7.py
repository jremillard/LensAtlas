"""US11150451B2/example-7: zoom lens, 13 elements, 51.5 to 242.46 mm, f/4.45 to 6.35. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d10, d18, d22, d24
    1: (51.5, 4.45, 16.3, 7.439, 52.75, 8.81, 5.129, 15.999707),
    2: (146.99, 5.16, None, 53.047, 17.177, 7.217, 16.686, 15.98971),
    3: (242.46, 6.35, None, 60.838, 2.577, 3.78, 36.933, 15.959494),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -5.26085e-06, -1.54081e-09, -2.6426e-11),
}  # fmt: skip


def rows(d5, d10, d18, d22, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (116.77666, 2.0, (1.8919, 37.1)),  # 1
        (66.26478, 8.804, (1.49782, 82.6)),
        (-157.07732, 0.15, None),
        (56.71957, 3.051, (1.48749, 70.3)),
        (72.61791, d5, None),  # 5
        (-136.32692, 1.5, (1.618, 63.3)),
        (90.78344, 1.745, None),
        (-67.4603, 1.5, (1.618, 63.3)),
        (43.53314, 2.942, (1.84666, 23.8)),
        (121.70198, d10, None),  # 10
        (INF, 1.0, None),  # 11: stop
        (21.27766, 6.876, (1.55332, 71.7)),
        (-187.46379, 9.566, None),
        (22.50666, 4.454, (1.49782, 82.6)),
        (-22.13521, 1.5, (1.95375, 32.3)),  # 15
        (21.56753, 6.178, None),
        (40.28651, 5.404, (1.69895, 30.1)),
        (-39.80095, d18, None),
        (-31.69688, 2.781, (1.62004, 36.4)),
        (-20.94278, 5.719, None),  # 20
        (-17.59612, 1.5, (1.618, 63.3)),
        (128.08217, d22, None),
        (-151.04365, 2.691, (1.48749, 70.3)),
        (-69.67045, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11150451B2/example-7")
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
