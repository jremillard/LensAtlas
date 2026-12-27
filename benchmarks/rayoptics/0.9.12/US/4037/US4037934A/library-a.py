"""US4037934A/library-a: microscope objective, f = 1, f/0.55. RayOptics 0.9.12."""

import json
import math

import numpy as np
from opticalglass.glassfactory import create_glass
from opticalglass.opticalmedium import InterpolatedMedium
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from scipy.optimize import brentq

WAVELENGTHS = (486.1327, 587.5618, 656.2725)
HEIGHTS = (0.0, 0.037, 0.0556)  # real image heights of the fields
F_NUMBER = 0.55
STOP = 1
START = 3.0  # object plane in front of the first vertex for the traced rays
BK7 = (create_glass("N-BK7", "Schott"),)

INDICES = {  # listed at the three wavelengths, by index and Abbe number
    (1.487, 84.5): (1.4909333, 1.4870012, 1.4851722),
    (1.618, 63.4): (1.6247543, 1.6180019, 1.6150105),
    (1.4339, 95.2): (1.4369864, 1.4339009, 1.4324304),
    (1.74, 28.3): (1.7585727, 1.7400051, 1.732435),
    (1.774, 49.4): (1.7849651, 1.7740031, 1.7693034),
}

ROWS = [  # radius (0 is flat), thickness, medium
    (-7.543, 0.764, (1.487, 84.5)),
    (-1.212, 0.17373, (1.618, 63.4)),
    (-5.787, 0.069, ()),
    (8.101, 0.933, (1.618, 63.4)),
    (-16.383, 0.78, ()),
    (1.396, 1.077, (1.4339, 95.2)),
    (-1.755, 0.13878, (1.74, 28.3)),
    (-21.33, 0.15576, ()),
    (1.164, 0.417, (1.4339, 95.2)),
    (5.722, 0.017, ()),
    (0.591, 0.59, (1.774, 49.4)),
    (0.704, 0.09556608624, ()),
    (0.0, 0.06, BK7),
    (0.0, 0.00002, ()),
]


def medium(glass):
    if glass not in INDICES:
        return glass
    return (InterpolatedMedium("/".join(map(str, glass)), pairs=list(zip(WAVELENGTHS, INDICES[glass]))),)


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
        sm.add_surface([radius, thickness, *medium(glass)])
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


def aim(target, guess, direction, wavelength):
    """Newton iteration for the start point of the ray through `target` on the stop."""
    xy = guess.copy()
    for _ in range(30):
        ray = trace.trace(lens, np.array([*xy, 0.0]), direction, wavelength)[0]
        miss = ray[STOP][0][:2] - target
        if np.abs(miss).max() < 1e-9 * stop_radius:
            return ray, xy
        columns = []
        for step in 1e-7 * np.eye(2):
            moved = trace.trace(lens, np.array([*(xy + step), 0.0]), direction, wavelength)[0]
            columns.append((moved[STOP][0][:2] - target - miss) / 1e-7)
        xy = xy - np.linalg.solve(np.column_stack(columns), miss)
    raise RuntimeError("ray not aimed")


def field(angle):
    """Direction and paraxial start point of the chief ray, field angle in radians."""
    direction = np.array([0.0, math.sin(angle), math.cos(angle)])
    return direction, np.array([0.0, -math.tan(angle) * (fod.enp_dist + START)])


def chief_height(angle):
    direction, centre = field(angle)
    ray, _ = aim(np.zeros(2), centre, direction, WAVELENGTHS[1])
    return abs(float(ray[-1][0][1]))


largest = 0.0
for height in HEIGHTS:
    angle = 0.0
    if height:
        guess = math.atan(height / focal)
        angle = brentq(lambda a: chief_height(a) - height, 0.5 * guess, 1.5 * guess)
    direction, centre = field(angle)
    for wavelength in WAVELENGTHS:
        for t in (math.pi / 2, -math.pi / 2):  # top and bottom edge rays
            shift = np.zeros(2)  # from the paraxial guess, carried from ring to ring
            for r in np.linspace(0.0, 1.0, 11):
                p = np.array([r * math.cos(t), r * math.sin(t)])
                guess = centre + p * epd / 2
                ray, xy = aim(p * stop_radius, guess + shift, direction, wavelength)
                shift = xy - guess
            largest = max(largest, math.hypot(*ray[-1][0][:2]))

# Front group of the patent: rows 6 to 12; rear group: rows 1 to 5 (the file is reversed).
print(json.dumps({"f": focal, "fii_fi": focal_length(ROWS[:5]) / focal_length(ROWS[5:12]),
                  "zemax_f": abs(focal), "zemax_bf": fod.bfl, "zemax_ih": largest}))
