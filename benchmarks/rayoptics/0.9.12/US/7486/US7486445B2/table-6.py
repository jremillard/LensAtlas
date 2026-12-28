"""US7486445B2/table-6: microscope objective, 15 elements, 3 mm, NA 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.4

ROWS = [  # radius (0 is flat), thickness, index
    (8.1656, 5.5869, 1.8),  # 1
    (16.5008, 2.1379, 1.5163),
    (3.3602, 2.38, None),
    (-3.4357, 1.0, 1.61336),
    (6.3221, 6.0366, 1.49692),  # 5
    (-5.7331, 0.5564, None),
    (111.2141, 1.0, 1.63797),
    (11.7519, 4.512, 1.43873),
    (-7.0014, 0.65, None),
    (-6.4397, 1.0, 1.63797),  # 10
    (33.2401, 2.7514, 1.43873),
    (-13.5205, 0.2, None),
    (12.7994, 3.7597, 1.43873),
    (-30.7512, 1.0, 1.63797),
    (9.5805, 6.3021, 1.49692),  # 15
    (-15.6845, 0.1819, None),
    (17.9821, 1.9585, 1.56879),
    (0.0, 0.0996, None),
    (5.4383, 4.7312, 1.58909),
    (4.8347, 0.15, None),  # 20
    (2.4236, 2.4899, 1.88298),
    (1.1911, 0.45, 1.5163),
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
