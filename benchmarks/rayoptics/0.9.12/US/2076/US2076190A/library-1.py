"""US2076190A/library-1: Petzval projection lens with field flattener, f/1.6. RayOptics 0.9.12."""

import json
import math

import numpy as np
from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D = 587.5618  # nm, for the values of the patent
ZEMAX = 550.0  # for the values of the Zemax file
FIELDS = (0.0, 5.0, 8.0)
F_NUMBER = 1.6
START = 20.0  # object plane in front of the first vertex for the traced rays

FRONT = (1.52628, 59.6)
MIDDLE = (1.51385, 64.0)
FLINT = (1.61644, 36.6)
LISTED = {FRONT: 1.5281676, FLINT: 1.6200119, MIDDLE: 1.5155689}  # indices at 0.55 um

ROWS = [  # radius, thickness, (index, Abbe number)
    (71.4, 21.9, FRONT),  # stop
    (-68.3, 3.52, FLINT),
    (936.0, 77.3, ()),
    (34.75, 17.54, MIDDLE),
    (-53.4, 3.52, FLINT),
    (235.5, 19.6, ()),
    (-34.75, 1.985, FLINT),
    (-246.8, 5.483242792, ()),
]


def build(rows, object_distance=1e10, epd=0.1, wavelength=D):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=8.0, flds=list(FIELDS))
    osp["wvls"] = WvlSpec([(wavelength, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = object_distance
    for number, (radius, thickness, glass) in enumerate(rows, start=1):
        if glass and wavelength == ZEMAX:
            glass = (ConstantIndex(LISTED[glass], f"n{number}"),)
        sm.add_surface([radius, thickness, *glass])
        if number == 1:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


patent = first_order(build(ROWS))
zemax = first_order(build(ROWS, wavelength=ZEMAX))
epd = zemax.efl / F_NUMBER
lens = build(ROWS, START, epd, ZEMAX)["seq_model"]

# The stop is the first surface, so a ray that meets it at height y starts on the plane of the
# object at y minus the way it climbs to that point of the curved surface.
largest = 0.0
for angle in map(math.radians, FIELDS):
    direction = np.array([0.0, math.sin(angle), math.cos(angle)])
    for y in (epd / 2, -epd / 2):  # top and bottom edge rays
        radius = ROWS[0][0]
        sag = radius - math.sqrt(radius**2 - y**2)
        start = np.array([0.0, y - (START + sag) * math.tan(angle), 0.0])
        ray = trace.trace(lens, start, direction, ZEMAX)[0]
        largest = max(largest, math.hypot(*ray[-1][0][:2]))

print(
    json.dumps(
        {
            "f": patent.efl,
            "f_1_3": first_order(build(ROWS[:3])).efl,
            "f_4_6": first_order(build(ROWS[3:6])).efl,
            "f_7_8": first_order(build(ROWS[6:])).efl,
            "bf": patent.bfl,
            "zemax_f": abs(zemax.efl),
            "zemax_bf": zemax.bfl,
            "zemax_ih": largest,
        }
    )
)
