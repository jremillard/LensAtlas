"""US5798869A/embodiment-1: microscope objective, 11 elements, 5 mm, NA 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 10

ROWS = [  # radius (0 is flat), thickness, index
    (-11.23, 5.6, 1.52682),  # 1
    (15.077, 6.9, 1.6175),
    (-25.968, 12.5, None),
    (-188.206, 1.7, 1.52682),
    (18.275, 7.0, 1.43385),  # 5
    (-18.275, 1.7, 1.74),
    (-32.616, 0.2, None),
    (20.151, 6.3, 1.43385),
    (-16.097, 1.5, 1.7552),
    (-55.24, 1.0, None),  # 10
    (17.097, 4.0, 1.49782),
    (-127.147, 0.1, None),
    (8.965, 4.0, 1.49782),
    (16.881, 0.25, None),
    (5.724, 6.0, 1.76684),  # 15
    (1.031, 0.65, 1.5168),
    (0.0, 0.1713, 1.51536),
    (0.0, 0.17, 1.523),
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
