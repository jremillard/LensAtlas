"""US5852515A/library-c: stereo microscope objective, six elements, f = 200. RayOptics 0.9.12."""

import json
import math

import numpy as np
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

WAVELENGTHS = (486.1327, 587.5618, 656.2725)
FIELDS = (0.0, 2.0, 4.0)
EPD = 50.0
STOP = 7
START = 10.0  # object plane in front of the first vertex for the traced rays

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (44.1653, 7, (1.48749, 70.21)),
    (200.473, 0.8, ()),
    (45.1729, 4.9, (1.497, 81.61)),
    (74.1478, 1, ()),
    (31.2811, 11.4965, (1.497, 81.61)),
    (139.0851, 5.6941, (1.8044, 39.59)),
    (21.0069, 28.9681, ()),  # stop
    (-27.1947, 4.2, (1.48749, 70.21)),
    (-79.5088, 1.9322, ()),
    (84.549, 5.0287, (1.6398, 34.46)),
    (0.0, 71.57962344, ()),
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
        for py in (1.0, -1.0):  # top and bottom edge rays
            start = np.array([0.0, centre + py * EPD / 2, 0.0])
            ray = trace.trace(lens, start, direction, wavelength)[0]
            largest = max(largest, math.hypot(*ray[-1][0][:2]))

print(
    json.dumps(
        {
            "f": fod.efl,
            "f_1_4": group(1, 4),
            "f_5_7": group(5, 7),
            "f_8_9": group(8, 9),
            "f_10_11": group(10, 11),
            "wd": fod.bfl,
            "zemax_f": abs(fod.efl),
            "zemax_bf": fod.bfl,
            "zemax_ih": largest,
        }
    )
)
