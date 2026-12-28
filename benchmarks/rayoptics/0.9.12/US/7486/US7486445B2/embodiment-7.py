"""US7486445B2/embodiment-7: microscope objective, 15 elements, 3 mm, NA 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.4

ROWS = [  # radius (0 is flat), thickness, index
    (7.1509, 5.2239, 1.738),  # 1
    (30.6009, 1.7874, 1.48745),
    (2.9053, 2.1844, None),
    (-2.9264, 1.0, 1.63797),
    (9.8163, 4.7091, 1.49692),  # 5
    (-5.0977, 0.144, None),
    (-122.4166, 1.0, 1.63797),
    (10.1548, 4.4472, 1.43873),
    (-10.3306, 0.5967, None),
    (-25.6089, 1.099, 1.63797),  # 10
    (13.2349, 3.9658, 1.43873),
    (-22.5473, 2.1217, None),
    (10.205, 4.4423, 1.49692),
    (-36.0738, 1.0, 1.63797),
    (6.9187, 6.5664, 1.49692),  # 15
    (-57.7398, 0.2, None),
    (15.6297, 1.8853, 1.56879),
    (0.0, 0.1, None),
    (4.6584, 4.0482, 1.58909),
    (4.6997, 0.15, None),  # 20
    (2.015, 1.9082, 1.88298),
    (1.0707, 0.48, 1.5163),
    (0.0, 0.16, 1.51483),
    (0.0, 0.17, 1.52426),
    (0.0, 0.0, None),  # 25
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
