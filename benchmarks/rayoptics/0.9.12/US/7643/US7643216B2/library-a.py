"""US7643216B2/library-a: microscope objective, f = 50, f/0.9. RayOptics 0.9.12."""

import json
import math

import numpy as np
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

WAVELENGTHS = (486.1327, 587.5618, 656.2725)
FIELDS = (0.0, 5.0, 8.0)
F_NUMBER = 0.9
STOP = 5
START = 10.0  # object plane in front of the first vertex for the traced rays

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 10.0, ()),
    (258.513, 8.8, (1.49845, 81.3)),
    (-79.7217, 6.0, (1.60718, 37.76)),
    (-193.866, 7.59559, ()),
    (-48.6973, 9.4, (1.58482, 40.56)),
    (-172.7772, 6.71704, ()),
    (-334.943, 22.7, (1.49845, 81.3)),
    (-65.5505, 0.2, ()),
    (86.5932, 21.2, (1.49845, 81.3)),
    (-86.5932, 9.0, (1.74794, 44.6)),
    (-487.025, 0.2, ()),
    (61.77, 10.0, (1.49845, 81.3)),
    (156.2255, 0.2, ()),
    (45.6448, 12.7, (1.49845, 81.3)),
    (143.2834, 34.01168179, ()),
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


largest = 0.0
for angle in FIELDS:
    a = math.radians(angle)
    direction = np.array([0.0, math.sin(a), math.cos(a)])
    centre = np.array([0.0, -math.tan(a) * (fod.enp_dist + START)])
    for wavelength in WAVELENGTHS:
        for t in (math.pi / 2, -math.pi / 2):  # top and bottom edge rays
            shift = np.zeros(2)  # from the paraxial guess, carried from ring to ring
            for r in np.linspace(0.0, 1.0, 11):
                p = np.array([r * math.cos(t), r * math.sin(t)])
                guess = centre + p * epd / 2
                ray, xy = aim(p * stop_radius, guess + shift, direction, wavelength)
                shift = xy - guess
            largest = max(largest, math.hypot(*ray[-1][0][:2]))

print(json.dumps({"f": fod.efl, "wd": fod.bfl, "zemax_f": abs(fod.efl),
                  "zemax_bf": fod.bfl, "zemax_ih": largest}))
