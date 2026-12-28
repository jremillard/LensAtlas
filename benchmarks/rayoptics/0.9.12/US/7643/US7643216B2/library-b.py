"""US7643216B2/library-b: microscope objective, f = 100, f/1.8. RayOptics 0.9.12."""

import json
import math

import numpy as np
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTHS = (486.1327, 587.5618, 656.2725)
FIELDS = (0.0, 6.0, 12.0)
F_NUMBER = 1.8
STOP = 5
START = 10.0  # object plane in front of the first vertex for the traced rays

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 10, ()),
    (-613.122, 14, (1.62247, 63.19)),
    (-41.8692, 7.8, (1.51872, 63.96)),
    (-152.2544, 11.20295, ()),
    (-45.6448, 8.7, (1.61664, 44.27)),
    (-120.5853, 1.91858, ()),
    (128.6295, 14.7, (1.49845, 81.05)),
    (-101.082, 0.15, ()),
    (133.3541, 9.7, (1.75844, 52.09)),
    (45.975, 27, (1.49845, 81.05)),
    (-109.0283, 81.10256702, ()),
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
            try:
                for r in np.linspace(0.0, 1.0, 11):
                    p = np.array([r * math.cos(t), r * math.sin(t)])
                    guess = centre + p * epd / 2
                    ray, xy = aim(p * stop_radius, guess + shift, direction, wavelength)
                    shift = xy - guess
            except (TraceError, RuntimeError):
                continue  # no ray reaches this edge of the stop: the bottom one at 12 degrees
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
