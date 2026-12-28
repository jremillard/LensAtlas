"""US5739957A/lens-1: microscope objective, 10 elements, 9 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius (0 is flat), thickness, index
    (-21.826, 1.7, 1.48749),  # 1
    (14.391, 5.0, 1.58144),
    (-34.346, 4.99, None),
    (24.249, 1.7, 1.59551),
    (12.709, 7.0, 1.43389),  # 5
    (-10.768, 1.6, 1.6134),
    (104.259, 0.41, None),
    (14.333, 3.68, 1.56907),
    (70.158, 4.21, None),
    (8.585, 4.5, 1.43389),  # 10
    (-19.488, 1.5, 1.59551),
    (11.135, 2.7, None),
    (6.142, 2.0, 1.56907),
    (26.297, 0.17, None),
    (3.43, 2.9, 1.7865),  # 15
    (2.757, 0.83, None),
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
print(json.dumps(out))
