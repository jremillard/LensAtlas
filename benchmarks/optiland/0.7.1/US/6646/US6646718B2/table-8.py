"""Lithography lens with a concave mirror, 157 nm, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1571  # um
STOP = 35
EPD = 1.0  # no value depends on it
DISTANCE = 34.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 4.90231706e-09, 3.08634889e-14, -9.53005325e-19, -6.06316417e-24, 6.11462814e-28, -8.64346302e-32),
    9: (0.0, 5.33460884e-09, -9.73867225e-14, 3.28422058e-18, -1.50550421e-22, 0.0, 0.0),
    12: (0.0, 5.33460884e-09, -9.73867225e-14, 3.28422058e-18, -1.50550421e-22, 0.0, 0.0),
    22: (0.0, -2.42569449e-09, -3.96137865e-14, 2.47855149e-18, -7.95092779e-23, 0.0, 0.0),
    23: (0.0, 6.74111232e-09, 2.57289693e-14, 2.8130902e-18, -6.70057831e-23, -5.06272344e-28, 4.81282974e-32),
    34: (0.0, -2.28889624e-08, 1.88390559e-14, -2.86010656e-17, 3.18575336e-21, -1.45886017e-25, 1.08492931e-29),
    39: (0.0, -3.40212872e-08, 1.08008877e-12, -4.33814531e-17, 7.40125614e-21, -5.66856812e-25, 0.0),
    43: (0.0, 3.15395039e-08, -4.30010133e-12, -3.11663337e-16, 3.64089769e-20, -1.06073268e-24, 0.0),
    44: (0.0, 2.16574623e-08, 6.67182801e-13, -4.46519932e-16, 3.71571535e-20, 0.0, 0.0),
    47: (0.0, -2.15121397e-08, 1.65301726e-11, 5.03883747e-15, -1.03441815e-17, 6.29122773e-21, -1.44097714e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1, None),  # 1
    (276.72475738, 40.0, 1.5597099),
    (1413.944109416, 95.0, None),
    (INF, -11.0, "mirror"),
    (INF, -433.237005445, None),  # 5
    (195.924336384, -17.295305525, 1.5597099),
    (467.658808527, -40.841112468, None),
    (241.385736441, -15.977235467, 1.5597099),
    (857.2117274, -21.649331094, None),
    (INF, -1e-05, None),  # 10
    (253.074839896, 21.649331094, "mirror"),
    (857.2117274, 15.977235467, 1.5597099),
    (241.385736441, 40.841112468, None),
    (467.658808527, 17.295305525, 1.5597099),
    (195.924336384, 419.981357165, None),  # 15
    (INF, 6.25565828, None),
    (INF, -42.609155219, "mirror"),
    (INF, -67.449547115, None),
    (-432.544479547, -37.784311058, 1.5597099),
    (522.188532471, -113.756133662, None),  # 20
    (263.167605725, -33.768525968, 1.5597099),
    (291.940616829, -14.536591424, None),
    (-589.642961222, -20.449887046, 1.5597099),
    (5539.698828792, -443.944079795, None),
    (-221.780582003, -9.0, 1.5597099),  # 25
    (-153.071443064, -22.790060084, None),
    (-309.446967518, -38.542735318, 1.5597099),
    (2660.227900099, -0.100022286, None),
    (-23655.354584194, -12.899131182, 1.5597099),
    (1473.189213176, -9.318886362, None),  # 30
    (652.136459374, -16.359499814, 1.5597099),
    (446.489459129, -0.1, None),
    (-174.59350705, -25.90031378, 1.5597099),
    (-392.239615259, -14.064505431, None),
    (INF, -2.045119392, None),  # 35
    (-7497.306838492, -16.759051656, 1.5597099),
    (-318.210831711, -8.891640764, None),
    (-428.724465129, -41.295806263, 1.5597099),
    (-3290.097860119, -7.377912006, None),
    (-721.012739719, -33.927118706, 1.5597099),  # 40
    (272.650872353, -6.871397517, None),
    (-131.257556743, -38.826450065, 1.5597099),
    (-632.112566477, -4.409527396, None),
    (-342.127616157, -37.346293509, 1.5597099),
    (-449.261078744, -4.859754445, None),  # 45
    (-144.034814702, -34.792179308, 1.5597099),
    (751.263321098, -11.999872684, None),  # 47
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6646718B2/table-8")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
