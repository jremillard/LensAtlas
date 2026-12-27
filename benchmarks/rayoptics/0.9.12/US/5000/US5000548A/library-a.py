"""US5000548A/library-a: four-element microscope objective, finite object. RayOptics 0.9.12."""

import json
import math

import numpy as np
from opticalglass.glassfactory import create_glass
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

WAVELENGTHS = (486.1327, 587.5618, 656.2725)
FIELDS = (0.0, 0.5)  # object heights
OBJECT = 12.893
NA = 0.25
STOP = 6

LAC7 = (create_glass("LAC7", "Hoya"),)
CAF2 = (create_glass("CAF2", "misc"),)

ROWS = [  # radius, thickness, medium
    (15.387, 1.106, LAC7),
    (7.278, 0.131, ()),
    (7.596, 2.902, CAF2),
    (-8.722, 6.693, ()),
    (407.06, 1.091, LAC7),
    (9.338, 0.1, ()),
    (8.876, 3.025, CAF2),
    (-14.249, 170.0, ()),
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=1.0)
    osp["fov"] = FieldSpec(osp, key=["object", "height"], value=max(FIELDS), flds=list(FIELDS))
    osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=1)
    sm.do_apertures = False
    sm.gaps[0].thi = OBJECT
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *glass])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


opm = build()
fod = opm["analysis_results"]["parax_data"].fod
lens = opm["seq_model"]

# The rays fill the paraxial entrance pupil, whose size follows from the numerical aperture.
distance = OBJECT + fod.enp_dist  # object to entrance pupil
pupil_radius = distance * math.tan(math.asin(NA))
largest = 0.0
for height in FIELDS:
    start = np.array([0.0, height, 0.0])
    for wavelength in WAVELENGTHS:
        for r in np.linspace(0.0, 1.0, 21):
            for t in np.radians(np.linspace(-90, 90, 37)):
                aim = np.array([r * math.cos(t) * pupil_radius, r * math.sin(t) * pupil_radius, distance])
                direction = (aim - start) / np.linalg.norm(aim - start)
                ray = trace.trace(lens, start, direction, wavelength)[0]
                largest = max(largest, math.hypot(*ray[-1][0][:2]))

print(json.dumps({"bf": fod.img_dist, "zemax_f": abs(fod.efl), "zemax_bf": fod.bfl,
                  "zemax_mag": abs(fod.m), "zemax_ih": largest}))
