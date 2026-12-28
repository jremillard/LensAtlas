"""US7643216B2/library-d: microscope objective, f = 65.59, f/1.23. RayOptics 0.9.12."""

import json
import math

import numpy as np
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

WAVELENGTHS = (486.1327, 587.5618, 656.2725)
FIELDS = (0.0, 6.0, 10.0)
F_NUMBER = 1.23
STOP = 5
START = 10.0  # object plane in front of the first vertex for the traced rays

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 10, ()),
    (125.885, 12.2, (1.498, 81.1)),
    (-68.294, 4.5, (1.716, 53.6)),
    (-237.162, 8.2, ()),
    (-48.347, 14.4, (1.489, 70.2)),
    (-89.771, 1.77, ()),
    (254.821, 17.9, (1.44, 94.6)),
    (-71.814, 0.2, ()),
    (415.764, 4.5, (1.716, 53.6)),
    (46.308, 20.5, (1.44, 94.6)),
    (-135.296, 0.21, ()),
    (46.98, 15, (1.498, 81.1)),
    (378.759, 49.65037347, ()),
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

print(
    json.dumps(
        {
            "f": fod.efl,
            "wd": fod.bfl,
            "zemax_f": abs(fod.efl),
            "zemax_bf": fod.bfl,
            "zemax_ih": largest,
        }
    )
)
