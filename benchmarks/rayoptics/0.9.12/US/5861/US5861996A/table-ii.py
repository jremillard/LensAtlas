"""US5861996A/table-ii: microscope objective, 10 elements, 3.33 mm, NA 0.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.661

ROWS = [  # radius (0 is flat), thickness, index
    (-12.59, 1.5, 1.60311),  # 1
    (5.76, 3.13, 1.60342),
    (-22.02, 20.0, None),
    (-11.41, 3.0, 1.552),
    (10.24, 5.5, 1.43388),  # 5
    (-14.03, 0.13, None),
    (29.48, 6.5, 1.43388),
    (-8.65, 1.5, 1.57501),
    (-40.18, 1.88, None),
    (13.67, 7.0, 1.44488),  # 10
    (-11.5, 2.0, 1.60342),
    (-21.25, 0.25, None),
    (8.7, 3.63, 1.47982),
    (25.78, 0.25, None),
    (3.92, 4.75, 1.60311),  # 15
    (2.39, 0.85, None),
    (0.0, 0.17, 1.522),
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
print(json.dumps(out))
