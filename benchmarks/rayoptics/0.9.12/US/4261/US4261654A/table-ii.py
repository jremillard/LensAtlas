"""US4261654A/table-ii: microscope objective, 11 elements, 1.8239 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.28311

ROWS = [  # radius (0 is flat), thickness, index
    (-18.867, 2.0, 1.622896),  # 1
    (3.79, 4.0, 1.784443),
    (5.0, 1.37, None),
    (-11.9, 3.3, 1.723254),
    (-4.6, 1.0, 1.698749),  # 5
    (-7.19, 0.1, None),
    (5.94, 3.5, 1.433843),
    (-3.92, 1.0, 1.781607),
    (115.2, 0.98, None),
    (11.295, 4.0, 1.433843),  # 10
    (-3.79, 1.1, 1.761555),
    (-5.187, 0.3, None),
    (4.515, 3.34, 1.433843),
    (-4.73, 0.55, 1.607286),
    (153.375, 0.05, None),  # 15
    (1.693, 1.81, 1.781607),
    (1.659, 0.48953, None),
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
