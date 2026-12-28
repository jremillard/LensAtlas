"""US12493165B2/example-4: microscope objective, 6 elements, 45 mm, NA 0.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 11.7

ROWS = [  # radius (0 is flat), thickness, index
    (12.3154, 4.037, 1.51823),  # 1
    (-85.5752, 1.001, None),
    (9.5667, 2.564, 1.43875),
    (-29.1238, 3.224, 1.804),
    (7.376, 12.552, None),  # 5
    (-8.0645, 3.331, 1.57501),
    (17.3049, 5.159, 1.43875),
    (-11.8701, 0.3, None),
    (66.3467, 1.533, 1.883),
    (-26.3865, 16.31, None),  # 10
    (0.0, -0.00738, None),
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
out["fg1"] = float(build(ROWS[8:10]).fl_obj)
out["fg2"] = float(build(ROWS[2:8]).fl_obj)
out["fg3"] = float(build(ROWS[0:2]).fl_obj)
print(json.dumps(out))
