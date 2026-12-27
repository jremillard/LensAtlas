"""US1791276A/library-1: five-element microscope objective, f = 100. RayOptics 0.9.12."""

import json
import math

import numpy as np
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

WAVELENGTHS = (486.1327, 587.5618, 656.2725)
FIELDS = (0.0, 5.0, 10.0)
EPD = 30.0
STOP = 10
START = 10.0  # object plane in front of the first vertex for the traced rays

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (101.0, 16.0, (1.62, 36.3)),
    (-258.0, 1.0, ()),
    (0.0, 6.0, (1.6073, 59.5)),
    (33.19, 99.5, ()),
    (120.1, 14.0, (1.6073, 59.5)),
    (-113.0, 0.0, ()),
    (387.0, 7.0, (1.7174, 29.5)),
    (59.28, 4.0, ()),
    (87.1, 14.0, (1.5163, 64.0)),
    (-118.1, 164.3607986, ()),
]


def build(object_distance):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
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


fod = build(1e10)["analysis_results"]["parax_data"].fod
lens = build(START)["seq_model"]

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
                ray, _, _ = trace.trace(lens, start, direction, wavelength)
                largest = max(largest, math.hypot(*ray[-1][0][:2]))

print(json.dumps({"f": fod.efl, "zemax_f": abs(fod.efl), "zemax_bf": fod.bfl, "zemax_ih": largest}))
