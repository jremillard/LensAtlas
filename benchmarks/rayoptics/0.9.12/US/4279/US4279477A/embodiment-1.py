"""US4279477A/embodiment-1: microscope objective, 6 elements, 1 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.8

ROWS = [  # radius (0 is flat), thickness, index
    (4.5056, 0.1894, 1.43389),  # 1
    (-0.8443, 0.1086, 1.61659),
    (-2.3172, 0.0316, None),
    (1.0139, 0.1768, 1.48749),
    (3.6847, 1.2629, None),  # 5
    (0.4488, 0.1894, 1.43389),
    (-0.5891, 0.0436, 1.57957),
    (-4.3251, 0.0051, None),
    (0.3664, 0.2399, 1.61659),
    (0.2293, 0.00505, None),  # 10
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
out["fg1"] = float(build(ROWS[5:10]).fl_obj)
out["fg2"] = float(build(ROWS[0:5]).fl_obj)
print(json.dumps(out))
