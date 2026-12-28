"""US7245425B2/embodiment-8: microscope objective, 9 elements, 10 mm, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 12

ROWS = [  # radius (0 is flat), thickness, index
    (-12.655, 2.0, 1.5688),  # 1
    (16.113, 5.0, 1.7495),
    (-42.654, 16.9, None),
    (174.644, 2.0, 1.6126),
    (20.894, 7.5, 1.4978),  # 5
    (-13.67, 2.0, 1.7552),
    (-25.286, 0.1, None),
    (18.137, 7.0, 1.43385),
    (-23.57, 2.0, 1.6126),
    (0.0, 0.2, None),  # 10
    (14.983, 4.3, 1.4978),
    (56.82, 0.1, None),
    (10.602, 8.3, 1.7727),
    (8.301, 4.1, None),
    (0.0, 0.17, 1.523),  # 15
    (0.0, -0.00794, None),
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
