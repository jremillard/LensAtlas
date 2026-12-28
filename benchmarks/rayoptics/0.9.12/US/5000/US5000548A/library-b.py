"""US5000548A/library-b: four-element microscope objective, finite object. RayOptics 0.9.12."""

import json
import math

import numpy as np
from opticalglass.glassfactory import create_glass
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

WAVELENGTHS = (486.1327, 587.5618, 656.2725)
FIELDS = (0.0, 0.2, 0.4)  # object heights
OBJECT = 8.489
NA = 0.25
STOP = 6

LAC7 = (create_glass("LAC7", "Hoya"),)
CAF2 = (create_glass("CAF2", "misc"),)

ROWS = [  # radius, thickness, medium
    (14.783, 1.287, LAC7),
    (5.761, 0.05, ()),
    (5.842, 3.122, CAF2),
    (-6.772, 17.329, ()),
    (701.163, 1.306, LAC7),
    (10.413, 0.05, ()),
    (9.934, 3.225, CAF2),
    (-11.648, 170.0, ()),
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
        for py in (1.0, -1.0):  # top and bottom edge rays
            aim = np.array([0.0, py * pupil_radius, distance])
            direction = (aim - start) / np.linalg.norm(aim - start)
            direction *= math.copysign(1.0, distance)  # the pupil lies in front of the object
            ray = trace.trace(lens, start, direction, wavelength)[0]
            largest = max(largest, math.hypot(*ray[-1][0][:2]))

print(
    json.dumps(
        {
            "bf": fod.img_dist,
            "f": fod.efl,
            "zemax_f": abs(fod.efl),
            "zemax_bf": fod.bfl,
            "zemax_mag": abs(fod.m),
            "zemax_ih": largest,
        }
    )
)
