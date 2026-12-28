"""US12493165B2/example-3: microscope objective, 6 elements, 36 mm, NA 0.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 10.8

ROWS = [  # radius (0 is flat), thickness, index
    (9.962, 3.16, 1.51823),  # 1
    (-102.0044, 0.535, None),
    (7.6813, 3.133, 1.43875),
    (-24.6954, 1.5, 1.804),
    (5.5361, 7.807, None),  # 5
    (-7.2915, 4.66, 1.6134),
    (15.6126, 5.707, 1.43875),
    (-10.4061, 0.2, None),
    (36.1028, 1.847, 1.72916),
    (-25.0411, 20.289, None),  # 10
    (0.0, 0.0, None),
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
