"""US2645156A/library-1: five-element lens, f = 100, f/3.5. RayOptics 0.9.12."""

import json
import math

import numpy as np
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

WAVELENGTHS = (486.1327, 587.5618, 656.2725)
FIELDS = (0.0, 17.7, 26.6)
F_NUMBER = 3.5
STOP = 6
START = 10.0  # object plane in front of the first vertex for the traced rays

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (30.81, 7.702, (1.6511, 58.6)),
    (-89.35, 1.849, (1.60266, 38.4)),
    (580.308, 3.521, ()),
    (-80.63, 1.849, (1.64282, 47.9)),
    (28.34, 4.625, ()),
    (0.0, 2.554, ()),
    (0.0, 1.849, (1.58241, 40.6)),
    (32.19, 7.271, (1.69347, 53.5)),
    (-52.99, 82.04567992, ()),
]


MEMBERS = {"f12": (1, 3), "f3": (4, 5), "f45": (7, 9)}  # first and last surface


def build(object_distance, epd, rows=ROWS, stop=STOP):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=max(FIELDS), flds=list(FIELDS))
    osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=1)
    sm.do_apertures = False
    sm.gaps[0].thi = object_distance
    for number, (radius, thickness, glass) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *glass])
        if number == stop:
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


VIGNETTING = {
    0: (0.0, 0.0),
    17.7: (0.0569482, 0.0569544),
    26.6: (0.150454, 0.228827),
}  # field: (VDY, VCY)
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

out = {"f": fod.efl, "bf": fod.bfl}
for name, (first, last) in MEMBERS.items():  # each member alone in air
    member = build(1e10, 1.0, ROWS[first - 1 : last], stop=1)
    out[name] = member["analysis_results"]["parax_data"].fod.efl
out |= {"zemax_f": abs(fod.efl), "zemax_bf": fod.bfl, "zemax_ih": largest}
print(json.dumps(out))
