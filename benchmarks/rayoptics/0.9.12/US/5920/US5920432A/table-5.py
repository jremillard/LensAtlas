"""US5920432A/table-5: microscope objective, 11 elements, 5 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 9

ROWS = [  # radius (0 is flat), thickness, index
    (-12.914, 1.7, 1.48749),  # 1
    (10.834, 2.8, 1.60342),
    (-85.381, 19.503, None),
    (71.614, 1.134, 1.52682),
    (14.316, 7.6, 1.43385),  # 5
    (-8.23, 1.3, 1.552),
    (-43.833, 1.931, None),
    (19.121, 5.423, 1.48563),
    (-18.045, 1.0, 1.552),
    (-139.821, 0.2, None),  # 10
    (10.58, 6.5, 1.43385),
    (-16.839, 1.1, 1.57501),
    (99.348, 0.2, None),
    (7.748, 2.727, 1.56907),
    (14.391, 0.15, None),  # 15
    (3.704, 4.578, 1.45874),
    (3.752, 0.55, None),
    (0.0, 0.17, 1.52216),
]


def build(rows, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == min(STOP, len(rows)):
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
out["bf"] = float(lens.bfl)
print(json.dumps(out))
