"""US7869132B2/embodiment-6: microscope objective, 13 elements, 7.2041 mm, NA 1.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 15.2727

ROWS = [  # radius (0 is flat), thickness, index
    (57.1062, 3.9403, 1.738),  # 1
    (-73.9503, 7.6247, None),
    (24.4346, 1.985, 1.63775),
    (12.0786, 10.5896, None),
    (-7.7259, 4.2428, 1.741),  # 5
    (-42.2409, 10.2751, 1.497),
    (-13.0111, 0.8997, None),
    (31.4258, 1.5, 1.72916),
    (13.2615, 9.3702, 1.43875),
    (-15.4861, 1.8173, 1.61336),  # 10
    (-50.7843, 0.4909, None),
    (18.8909, 4.5572, 1.43875),
    (51.2909, 1.6833, 1.673),
    (13.1109, 7.8376, 1.497),
    (-37.9764, 0.9519, None),  # 15
    (12.2608, 5.0, 1.56907),
    (44.2568, 0.2884, None),
    (8.1014, 6.3714, 1.7725),
    (8.3317, 0.92, 1.45852),
    (0.0, 1.6846, 1.33422),  # 20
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
