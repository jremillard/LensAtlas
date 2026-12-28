"""US5852515A/library-a: stereo microscope objective, four elements, f = 300. RayOptics 0.9.12."""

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
    (128.4194, 5, (1.497, 81.61)),
    (-1400.5103, 2, ()),
    (58.7447, 6.5842, (1.6779, 55.33)),
    (-380.3135, 3.1819, (1.64769, 33.8)),  # stop
    (167.1297, 2.073, ()),
    (263.7734, 11.213, (1.6779, 55.33)),
    (47.1098, 229.9412597, ()),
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
            "f_1_2": group(1, 2),
            "f_3_5": group(3, 5),
            "f_6_7": group(6, 7),
            "wd": fod.bfl,
            "zemax_f": abs(fod.efl),
            "zemax_bf": fod.bfl,
            "zemax_ih": largest,
        }
    )
)
