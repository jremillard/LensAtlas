"""LensLibrary/Smith1998a: Cooke triplet, f = 52, f/3.5. RayOptics 0.9.12."""

import json
import math

import numpy as np
from opticalglass.opticalmedium import InterpolatedMedium
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

WAVELENGTHS = (486.1327, 587.5618, 656.2725)
ANGLES = (0.0, 11.3, 22.6)
F_NUMBER = 3.5
STOP = 6
START = 10.0  # object plane in front of the first surface for the traced rays


def glass(name, *indices):
    """The indices listed in lens.md."""
    return (InterpolatedMedium(name, pairs=list(zip(WAVELENGTHS, indices))),)


LAFN21 = glass("LAFN21", 1.7999198, 1.7883089, 1.7833135)
SF53 = glass("SF53", 1.7463473, 1.7283009, 1.7209592)

ROWS = [  # radius (0 is flat), thickness, material
    (0.0, 4.0, ()),
    (21.74267, 3.5, LAFN21),
    (400.8834, 4.321867, ()),
    (-43.54159, 1.5, SF53),
    (20.87459, 2.0, ()),
    (0.0, 4.854339, ()),  # stop
    (165.5048, 3.0, LAFN21),
    (-30.5771, 41.57679, ()),
    (0.0, 0.0, ()),
]


def build(object_distance):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=10.0)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=22.6, flds=list(ANGLES))
    osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=1)
    sm.do_apertures = False
    sm.gaps[0].thi = object_distance
    for number, (radius, thickness, medium) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *medium])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


fod = build(1e10)["analysis_results"]["parax_data"].fod
focal = abs(fod.efl)
epd = focal / F_NUMBER
lens = build(START)["seq_model"]

# The rays fill the paraxial entrance pupil.
largest = 0.0
for angle in map(math.radians, ANGLES):
    direction = np.array([0.0, math.sin(angle), math.cos(angle)])
    centre = -math.tan(angle) * (fod.enp_dist + START)
    for wavelength in WAVELENGTHS:
        for y in (epd / 2, -epd / 2):  # top and bottom edge rays
            ray = trace.trace(lens, np.array([0.0, centre + y, 0.0]), direction, wavelength)[0]
            largest = max(largest, math.hypot(*ray[-1][0][:2]))

print(json.dumps({"zemax_f": focal, "zemax_ih": largest}))
