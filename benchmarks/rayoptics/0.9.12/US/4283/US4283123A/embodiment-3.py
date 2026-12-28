"""US4283123A/embodiment-3: microscope objective, 5 elements, 1 mm, NA 0.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.5

ROWS = [  # radius (0 is flat), thickness, index
    (0.6401, 0.1479, 1.6425),  # 1
    (-2.5943, 0.0043, None),
    (0.4024, 0.1696, 1.62299),
    (0.5729, 0.0073, None),
    (0.0, 0.1537, 1.80518),  # 5
    (0.2118, 0.4047, None),
    (-0.8743, 0.1429, 1.64),
    (-0.3908, 0.0174, None),
    (0.4784, 0.0709, 1.6968),
    (3.2204, 0.3967, None),  # 10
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
