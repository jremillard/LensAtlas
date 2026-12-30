"""Camera lens, 6 elements, 28.919 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (17.8764, 0.81, 1.688931),  # 1
    (10.9986, 2.5, 1.882997),
    (52.4303, 2.5, None),
    (0.0, 4.0, None),
    (-12.8644, 1.2, 1.92286),  # 5
    (18.68, 4.56, 1.903658),
    (-11.4424, 3.6, None),
    (-8.2051, 1.0, 1.622992),
    (-22.7057, 1.07, None),
    (39.1563, 3.8, 1.903658),  # 10
    (-180.3179, 2.5, None),
    (0.0, 2.8, 1.55),
    (0.0, 7.323728, None),  # 13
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
