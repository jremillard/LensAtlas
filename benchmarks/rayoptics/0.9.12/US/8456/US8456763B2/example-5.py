"""Wide-angle lens, 6 elements, 1.25 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.062  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (18.328381, 1.831, 1.729),  # 1
    (2.729992, 2.285, None),
    (13.790212, 0.8, 1.805),
    (2.145045, 0.707, None),
    (9.351828, 3.6, 1.847),  # 5
    (-12.870878, 0.5, None),
    (8.083978, 1.779, 1.697),
    (-5.083981, 0.0, None),
    (0.0, 1.152, None),
    (4.207291, 1.715, 1.729),  # 10
    (-1.707381, 0.01, None),
    (-1.707381, 0.6, 1.847),
    (-25.782208, 0.5, None),
    (0.0, 0.15, 1.517),
    (0.0, 0.5, None),  # 15
    (0.0, 0.3, 1.517),
    (0.0, 0.748, None),  # 17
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
