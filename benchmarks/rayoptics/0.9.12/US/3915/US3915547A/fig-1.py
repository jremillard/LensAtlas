"""Camera lens, 8 elements, 198.018 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (186.7662, 17.399, 1.60729),  # 1
    (-186.7662, 5.1816, 1.61328),
    (0.0, 9.6266, None),
    (186.7662, 17.399, 1.60729),
    (-186.7662, 5.1816, 1.61328),  # 5
    (60.0202, 22.1996, 1.60729),
    (0.0, 4.9022, None),
    (-186.7662, 5.1816, 1.61328),
    (186.7662, 29.6926, None),
    (211.0232, 18.542, 1.60729),  # 10
    (-186.7662, 108.966, None),
    (-39.624, 1.9812, 1.72),
    (-60.0202, 7.493, None),  # 13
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["f_a"] = focal_length(build(ROWS[0:3]))
out["f_b"] = focal_length(build(ROWS[3:7]))
out["f_c"] = focal_length(build(ROWS[7:9]))
out["f_d"] = focal_length(build(ROWS[9:11]))
out["f_e"] = focal_length(build(ROWS[11:13]))
print(json.dumps(out))
