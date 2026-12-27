"""US9086579B2/embodiment-8: zoom lens, 6 elements, 6.002 to 22.293 mm, f/3.11 to 6.8. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d14
    1: (6.0016, 3.10505, 32.5816, 13.3496, 3.6863, 4.014, 0.410068),
    2: (11.4802, 4.45564, None, 5.7712, 10.0043, 2.8245, 0.379119),
    3: (22.2933, 6.80298, None, 0.8687, 19.2427, 2.9576, 0.439133),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -2.384e-04, 1.71303e-05, -5.54893e-06, 7.87052e-07, -6.73767e-08, 2.9188e-09, -4.91493e-11),
    4: (0.0, -3.90787e-04, -7.67537e-06, -8.52023e-07, 2.35459e-08, 4.02422e-11, 0.0, 0.0),
    9: (0.0, 6.69846e-04, -6.79852e-04, -8.09526e-05, 3.38044e-05, -6.0983e-06, 0.0, 0.0),
    10: (0.0, 6.26912e-03, -8.32267e-04, 8.91364e-05, -2.13792e-05, 0.0, 0.0, 0.0),
    11: (0.0, -7.32515e-05, 2.79056e-05, 3.38574e-06, -2.1214e-07, 3.63755e-09, 0.0, 0.0),
    12: (0.0, 2.92013e-04, -1.28032e-05, 6.67886e-06, -3.12278e-07, 4.49423e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (2000.0, 0.3, (1.72916, 54.7)),  # 1
        (6.0425, 1.2, None),
        (7.5862, 1.6267, (1.6069, 27)),
        (17.439, d4, None),
        (INF, -0.2, None),  # 5: stop
        (5.1333, 2.1187, (1.883, 40.8)),
        (-9.2255, 0.8961, (1.78472, 25.7)),
        (5.8614, 0.3752, None),
        (3.9068, 0.8, (1.52996, 55.8)),
        (4.0809, d10, None),  # 10
        (482.8647, 1.6733, (1.52996, 55.8)),
        (-10.2713, d12, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d14, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9086579B2/embodiment-8")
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
