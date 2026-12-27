"""US528155A/library-1: symmetric six-element lens, f = 240, f/8. RayOptics 0.9.12."""

import json
import math

import numpy as np
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

WAVELENGTHS = (486.1327, 587.5618, 656.2725)
FIELDS = (0.0, 17.7, 26.6)
F_NUMBER = 8.0
STOP = 5
START = 10.0  # object plane in front of the first vertex for the traced rays

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (45.835, 7.334, (1.6131, 56.3)),
    (-54.324, 1.833, (1.568, 56.0)),
    (19.853, 4.584, (1.515, 54.7)),
    (49.088, 5.5, ()),
    (0.0, 5.5, ()),
    (-49.088, 4.584, (1.515, 54.7)),
    (-19.853, 1.833, (1.568, 56.0)),
    (54.324, 7.334, (1.6131, 56.3)),
    (-45.835, 222.915804, ()),
]


def build(object_distance, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=max(FIELDS), flds=list(FIELDS))
    osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=1)
    sm.do_apertures = False
    sm.gaps[0].thi = object_distance
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *glass])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


focal = build(1e10, 1.0)["analysis_results"]["parax_data"].fod.efl
epd = focal / F_NUMBER
parax = build(1e10, epd)["analysis_results"]["parax_data"]
fod = parax.fod
stop_radius = abs(parax.ax_ray[STOP][0])
lens = build(START, epd)["seq_model"]


def aim(target, guess, direction, wavelength):
    """Newton iteration for the start point of the ray through `target` on the stop."""
    xy = guess.copy()
    for _ in range(30):
        ray = trace.trace(lens, np.array([*xy, 0.0]), direction, wavelength)[0]
        miss = ray[STOP][0][:2] - target
        if np.abs(miss).max() < 1e-9 * stop_radius:
            return ray, xy
        columns = []
        for step in 1e-6 * np.eye(2):
            moved = trace.trace(lens, np.array([*(xy + step), 0.0]), direction, wavelength)[0]
            columns.append((moved[STOP][0][:2] - target - miss) / 1e-6)
        xy = xy - np.linalg.solve(np.column_stack(columns), miss)
    raise RuntimeError("ray not aimed")


VIGNETTING = {0: (0.0, 0.0), 17.7: (0.0105037, 0.0774976), 26.6: (0.0354889, 0.230734)}  # field: (VDY, VCY)
largest = 0.0
for angle in FIELDS:
    shift_y, cut = VIGNETTING[angle]
    a = math.radians(angle)
    direction = np.array([0.0, math.sin(a), math.cos(a)])
    centre = np.array([0.0, -math.tan(a) * (fod.enp_dist + START)])
    for wavelength in WAVELENGTHS:
        for edge in (shift_y + 1 - cut, shift_y - 1 + cut):  # top and bottom edge rays
            shift = np.zeros(2)  # from the paraxial guess, carried from ring to ring
            for r in np.linspace(0.0, 1.0, 11):
                p = np.array([0.0, r * edge])
                guess = centre + p * epd / 2
                ray, xy = aim(p * stop_radius, guess + shift, direction, wavelength)
                shift = xy - guess
            largest = max(largest, math.hypot(*ray[-1][0][:2]))

print(json.dumps({"f": fod.efl, "zemax_f": abs(fod.efl), "zemax_bf": fod.bfl, "zemax_ih": largest}))
