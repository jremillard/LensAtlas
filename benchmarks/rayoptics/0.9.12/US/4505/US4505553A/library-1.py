"""US4505553A/library-1: eleven-element microscope objective, f = 1.62179, f/0.6. RayOptics 0.9.12."""

import json
import math

import numpy as np
from opticalglass.glassfactory import create_glass
from opticalglass.opticalmedium import InterpolatedMedium
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from scipy.optimize import brentq

WAVELENGTHS = (486.1327, 587.5618, 656.2725)
HEIGHTS = (0.0, 0.06288, 0.12592)  # real image heights of the fields
F_NUMBER = 0.6
STOP = 15
START = 2.0  # object plane in front of the first vertex for the traced rays


def listed(name, *indices):
    """Glass that the package does not have under this name: the listed indices."""
    return (InterpolatedMedium(name, pairs=list(zip(WAVELENGTHS, indices))),)


NBFD5 = (create_glass("NBFD5", "Hoya"),)
FDS9 = (create_glass("FDS9", "Hoya"),)
LAK14 = listed("LAK14", 1.7055126, 1.696803, 1.6929931)
CAF2 = (create_glass("CAF2", "misc"),)
KZFS4 = listed("KZFS4", 1.6231993, 1.6133999, 1.609196)
BK10 = listed("BK10", 1.5029566, 1.497821, 1.4955214)
SK14 = listed("SK14", 1.6100283, 1.6031104, 1.6000755)
F1 = listed("1.654/39.6", 1.665638, 1.6540032, 1.6491296)
F2 = listed("1.617/62.8", 1.6238107, 1.617002, 1.6139898)

ROWS = [  # radius, thickness, medium
    (-3.779824, 0.77392, NBFD5),
    (3.362896, 1.88016, FDS9),
    (-30.476192, 2.50672, ()),
    (70.50632, 0.752, LAK14),
    (4.4448, 4.3216, CAF2),
    (-4.44568, 0.84608, KZFS4),
    (-8.470096, 0.09408, ()),
    (14.01296, 2.33216, CAF2),
    (-14.010512, 0.09408, ()),
    (7.573968, 3.82608, CAF2),
    (-8.03616, 1.4344, F1),
    (4.722416, 3.44832, F2),
    (-12.27936, 0.09408, ()),
    (4.167667821, 1.84112, BK10),
    (7.232624, 0.07344, ()),
    (1.80132113, 1.99568, SK14),
    (1.624252731, 0.5841398463, ()),
]


def build(rows, object_distance, epd, stop=STOP):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=1)
    sm.do_apertures = False
    sm.gaps[0].thi = object_distance
    for number, (radius, thickness, glass) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *glass])
        if number == stop:
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(rows):
    return build(rows, 1e10, 0.1, stop=1)["analysis_results"]["parax_data"].fod.efl


focal = focal_length(ROWS)
epd = focal / F_NUMBER
parax = build(ROWS, 1e10, epd)["analysis_results"]["parax_data"]
fod = parax.fod
stop_radius = abs(parax.ax_ray[STOP][0])
lens = build(ROWS, START, epd)["seq_model"]


def field(angle):
    """Direction and paraxial entrance pupil centre on the start plane, angle in radians."""
    direction = np.array([0.0, math.sin(angle), math.cos(angle)])
    return direction, np.array([0.0, -math.tan(angle) * (fod.enp_dist + START)])


def chief_height(angle):
    """Real chief ray, aimed at the stop centre."""
    direction, xy = field(angle)
    for _ in range(30):
        ray = trace.trace(lens, np.array([*xy, 0.0]), direction, WAVELENGTHS[1])[0]
        miss = ray[STOP][0][1]
        if abs(miss) < 1e-9 * stop_radius:
            return abs(float(ray[-1][0][1]))
        moved = trace.trace(lens, np.array([xy[0], xy[1] + 1e-7, 0.0]), direction, WAVELENGTHS[1])[0]
        xy = xy - np.array([0.0, miss * 1e-7 / (moved[STOP][0][1] - miss)])
    raise RuntimeError("chief ray not aimed")


# The rays fill the paraxial entrance pupil.
largest = 0.0
for height in HEIGHTS:
    angle = 0.0
    if height:
        guess = math.atan(height / focal)
        angle = brentq(lambda a: chief_height(a) - height, 0.5 * guess, 1.5 * guess)
    direction, centre = field(angle)
    for wavelength in WAVELENGTHS:
        for py in (1.0, -1.0):  # top and bottom edge rays
            start = centre + np.array([0.0, py]) * epd / 2
            ray = trace.trace(lens, np.array([*start, 0.0]), direction, wavelength)[0]
            largest = max(largest, math.hypot(*ray[-1][0][:2]))

print(json.dumps({"f56_surfaces_1_7": focal_length(ROWS[0:7]),
                  "f3n_surfaces_11_12": focal_length([ROWS[10], (*ROWS[11][:2], ())]),
                  "zemax_f": abs(focal), "zemax_bf": fod.bfl, "zemax_ih": largest}))
