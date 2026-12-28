"""US3879111A/lens-1: microscope objective, 8 elements, 5.066 mm, NA 0.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 6.5858

ROWS = [  # radius (0 is flat), thickness, index
    (-5.803, 0.78, 1.62012),  # 1
    (27.195, 2.29, 1.72),
    (-8.3, 14.54, None),
    (11.865, 4.57, 1.48656),
    (-8.806, 0.88, 1.8044),  # 5
    (121.77, 0.56, None),
    (8.871, 4.33, 1.48656),
    (-9.205, 0.88, 1.57501),
    (-56.4, 0.28, None),
    (6.864, 1.68, 1.48656),  # 10
    (28.341, 0.25, None),
    (3.77, 3.92, 1.7737),
    (2.166, 0.717, None),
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
