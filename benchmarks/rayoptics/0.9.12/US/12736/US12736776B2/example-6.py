"""Wide-angle lens, 8 elements, 4.48 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.22  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.013, 0.622, 1.497),  # 1
    (6.05, 0.1, None),
    (7.973, 0.22, 1.68),
    (4.819, 0.1, None),
    (5.289, 0.319, 1.535),  # 5
    (23.454, 0.362, None),
    (-187.0, 0.301, 1.65),
    (-186.188, 0.207, None),
    (-7.1, 0.261, 1.535),
    (-7.169, 0.156, None),  # 10
    (3.466, 0.275, 1.614),
    (2.532, 0.173, None),
    (6.436, 0.43, 1.544),
    (-3.522, 0.734, None),
    (22.01, 0.36, 1.535),  # 15
    (1.549, 0.2, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.57, None),  # 18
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
