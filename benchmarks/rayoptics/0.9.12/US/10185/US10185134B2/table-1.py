"""Lens in the form of a ball, solid, 12 mm, f/2.5, 120 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.6  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (9.725, 2.0, 1.53),  # 1
    (7.725, 0.01, 1.56),
    (7.715, 2.054, 1.80518),
    (5.661, 0.01, 1.56),
    (5.651, 3.826, 1.90366),  # 5
    (1.825, 0.005, 1.315),
    (1.82, 3.64, 1.864),
    (-1.82, 0.01, 1.56),
    (-1.83, 3.826, 1.883),
    (-5.656, 0.01, 1.56),  # 10
    (-5.666, 4.3, 2.02204),
    (-9.966, 0.01, 1.56),
    (-9.976, 2.0, 1.54),
    (-11.976, 0.01, 1.56),  # 14
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
print(json.dumps(out))
