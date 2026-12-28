"""US7869132B2/embodiment-2: microscope objective, 13 elements, 7.1693 mm, NA 1.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 15.0554

ROWS = [  # radius (0 is flat), thickness, index
    (11.2539, 3.0, 1.673),  # 1
    (13.0019, 10.8562, None),
    (9.7277, 2.2, 1.48749),
    (7.713, 4.7658, None),
    (-5.6752, 2.2, 1.7725),  # 5
    (-50.0, 10.7922, 1.497),
    (-10.7404, 0.27, None),
    (28.5245, 1.9, 1.741),
    (15.0043, 9.7419, 1.43875),
    (-13.9356, 1.9, 1.673),  # 10
    (-35.016, 0.47, None),
    (18.4144, 9.804, 1.43875),
    (-15.1216, 1.9, 1.673),
    (-382.5801, 3.2954, 1.497),
    (-27.4292, 0.8091, None),  # 15
    (13.4012, 4.4573, 1.56907),
    (36.4575, 0.3662, None),
    (7.4259, 5.4888, 1.7725),
    (11.7569, 1.5, 1.45847),
    (0.0, 1.716, 1.33422),  # 20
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
