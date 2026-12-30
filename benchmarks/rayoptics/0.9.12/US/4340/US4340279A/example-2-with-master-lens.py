"""Camera lens with rear attachment, 14 elements, 103.2 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (36.507, 6.6, 1.62041),  # 1
    (188.701, 0.15, None),
    (26.228, 4.49, 1.6935),
    (46.022, 0.72, None),
    (59.856, 4.49, 1.58215),  # 5
    (14.933, 16.82, None),
    (-15.0878, 1.03, 1.7552),
    (763.68, 5.99, 1.6935),
    (-24.804, 0.15, None),
    (-74.82, 4.59, 1.8061),  # 10
    (-25.8206, 0.15, None),
    (107.328, 3.1, 1.6935),
    (-133.878, 1.0, None),
    (72.903, 1.3, 1.6968),
    (18.055, 1.52, None),  # 15
    (25.928, 6.6, 1.5927),
    (-35.553, 3.06, None),
    (-36.618, 5.2, 1.56732),
    (-20.509, 1.5, 1.83481),
    (18.929, 5.2, 1.56732),  # 20
    (131.495, 4.27, None),
    (104.558, 9.91, 1.51633),
    (-20.109, 0.15, None),
    (-668.882, 1.5, 1.8061),
    (61.709, 40.02148, None),  # 25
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_att"] = focal_length(build(ROWS[13:25]))
print(json.dumps(out))
