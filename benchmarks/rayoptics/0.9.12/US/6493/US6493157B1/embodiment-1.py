"""Camera lens, 8 elements, 3.47 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.17  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (20.8776, 3.82, 1.803965),  # 1
    (55.5712, 0.2, None),
    (10.6699, 1.2, 1.83477),
    (5.4204, 2.61, None),
    (-81.5625, 1.2, 1.83477),  # 5
    (6.6715, 3.6, None),
    (-27.8214, 4.77, 1.846587),
    (-10.4965, 4.79, None),
    (0.0, 0.28, None),
    (5.5157, 3.28, 1.574982),  # 10
    (-5.5157, 1.26, 1.846587),
    (6.8498, 0.43, None),
    (51.5053, 3.08, 1.754971),
    (-7.4585, 0.2, None),
    (9.9991, 2.93, 1.772469),  # 15
    (-65.9881, 2.0, None),
    (0.0, 2.45, 1.516314),
    (0.0, 1.89, None),
    (0.0, -0.05283688, None),  # 19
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
