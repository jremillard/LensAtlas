"""US7486445B2/embodiment-1: microscope objective, 14 elements, 3 mm, NA 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.4

ROWS = [  # radius (0 is flat), thickness, index
    (7.7632, 3.0954, 1.8),  # 1
    (19.267, 2.3235, None),
    (-306.4907, 0.8, 1.618),
    (3.9504, 2.3996, None),
    (-4.4583, 2.7618, 1.63797),  # 5
    (23.8545, 4.635, 1.60298),
    (-7.4348, 0.2, None),
    (-34.3563, 1.0, 1.63797),
    (15.5126, 3.6001, 1.43873),
    (-15.4221, 0.2, None),  # 10
    (21.673, 5.1029, 1.43873),
    (-9.8562, 1.0, 1.63797),
    (-120.688, 0.1998, None),
    (12.8352, 5.3364, 1.43873),
    (-15.0118, 1.0, 1.61336),  # 15
    (8.9524, 6.4359, 1.49692),
    (-17.1268, 0.1983, None),
    (7.3998, 4.4792, 1.56879),
    (30.9403, 0.12, None),
    (3.1856, 3.6211, 1.88298),  # 20
    (1.2824, 0.53, 1.5163),
    (0.0, 0.16, 1.51483),
    (0.0, 0.17, 1.52426),
    (0.0, 0.0, None),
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
