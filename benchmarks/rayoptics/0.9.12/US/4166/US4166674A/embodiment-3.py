"""US4166674A/embodiment-3: microscope objective, 6 elements, 1 mm, NA 0.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.26

ROWS = [  # radius (0 is flat), thickness, index
    (0.7606, 0.1253, 1.62041),  # 1
    (-3.2004, 0.0213, None),
    (0.3476, 0.1122, 1.497),
    (-0.7763, 0.2922, 1.5927),
    (0.142, 0.1362, None),  # 5
    (-0.1658, 0.0275, 1.72),
    (0.3508, 0.0991, 1.7725),
    (-0.2267, 0.0249, None),
    (0.6104, 0.0894, 1.8061),
    (-3.3947, 0.419, None),  # 10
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
