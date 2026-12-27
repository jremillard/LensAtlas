"""US5852515A/library-b: six-element lens, f = 300. RayOptics 0.9.12."""

import json
import math

import numpy as np
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

WAVELENGTHS = (486.1327, 587.5618, 656.2725)
FIELDS = (0.0, 2.0, 4.0)
EPD = 50.0
STOP = 4
START = 10.0  # object plane in front of the first vertex for the traced rays

ROWS = [  # radius, thickness, (index, Abbe number)
    (59.9883, 7.0, (1.48749, 70.21)),
    (-305.8585, 1.0, ()),
    (45.2752, 7.652, (1.497, 81.61)),
    (77.3291, 6.3079, ()),
    (48.3261, 8.3698, (1.51633, 64.15)),
    (-184.8373, 5.1552, (1.6668, 33.05)),
    (28.9792, 6.5, ()),
    (-74.8316, 3.5, (1.58913, 61.18)),
    (46.0791, 18.3043, ()),
    (123.5716, 6.0, (1.74077, 27.79)),
    (-300.052, 150.2015475, ()),
]


def build(rows, object_distance, stop=STOP):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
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


def paraxial(rows):
    return build(rows, 1e10, stop=1)["analysis_results"]["parax_data"].fod


def group(first, last):
    """Focal length of surfaces first to last in air."""
    return paraxial(ROWS[first - 1 : last]).efl


fod = build(ROWS, 1e10)["analysis_results"]["parax_data"].fod
lens = build(ROWS, START)["seq_model"]

# The rays fill the paraxial entrance pupil.
largest = 0.0
for angle in FIELDS:
    a = math.radians(angle)
    direction = np.array([0.0, math.sin(a), math.cos(a)])
    centre = -math.tan(a) * (fod.enp_dist + START)
    for wavelength in WAVELENGTHS:
        for r in np.linspace(0.0, 1.0, 21):
            for t in np.radians(np.linspace(-90, 90, 37)):
                start = np.array([r * math.cos(t) * EPD / 2, centre + r * math.sin(t) * EPD / 2, 0.0])
                ray = trace.trace(lens, start, direction, wavelength)[0]
                largest = max(largest, math.hypot(*ray[-1][0][:2]))

print(json.dumps({"f": fod.efl, "f_1_4": group(1, 4), "f_5_7": group(5, 7), "f_8_9": group(8, 9),
                  "f_10_11": group(10, 11), "wd": fod.bfl, "zemax_f": abs(fod.efl),
                  "zemax_bf": fod.bfl, "zemax_ih": largest}))
