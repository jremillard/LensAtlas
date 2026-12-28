"""US12189107B2/example-5: microscope scan lens, 11 elements, 60 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 7.50009

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 53.1, None),  # 1
    (-23.379, 5.0, 1.5168),
    (-521.0717, 9.0, 1.456),
    (-36.5677, 9.0, None),
    (-186.5659, 6.5, 1.49782),  # 5
    (-55.9777, 0.2, None),
    (323.4123, 8.0, 1.49782),
    (-70.7578, 0.2, None),
    (75.9315, 9.5, 1.456),
    (-109.1223, 2.5, 1.720467),  # 10
    (747.788, 0.2, None),
    (46.4635, 6.5, 1.49782),
    (136.4644, 0.2, None),
    (60.2797, 3.0, 1.738),
    (22.4138, 6.0, 1.808095),  # 15
    (28.1885, 2.5, None),
    (29.5269, 11.0, 1.456),
    (-60.8791, 2.5, 1.6516),
    (31.8482, 30.3736, None),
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
