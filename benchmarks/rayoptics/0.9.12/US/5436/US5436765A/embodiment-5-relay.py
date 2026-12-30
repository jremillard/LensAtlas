"""Relay lens for a head-mounted display, 8 elements, 14.619 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.73  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (80.99141, 1.0, 1.7552),  # 1
    (24.92726, 36.58627, None),
    (70.69727, 1.0, 1.48749),
    (13.98134, 1.715769, None),
    (25.50551, 1.0, 1.6727),  # 5
    (16.5204, 10.406194, 1.744),
    (-33.01851, 7.389077, None),
    (403.63217, 1.0, 1.7552),
    (20.12047, 9.088408, 1.48749),
    (-17.91058, 16.623492, None),  # 10
    (33.65736, 16.0, 1.55232),
    (-26.63178, 1.0, 1.7552),
    (0.0, -0.8094738, None),  # 13
]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
out["F_2"] = focal_length(build(ROWS[0:2]))
out["F_1"] = None  # this program cannot calculate it
print(json.dumps(out))
