"""US12298594B2/example-1: microscope objective, 13 elements, 3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.4  # nm
STOP = 1  # not given in the patent
EPD = 0.375001

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 17.61258, None),  # 1
    (0.0, -17.61258, None),
    (-30.23596, 2.5509, 1.50135),
    (15.56829, 21.66693, None),
    (361.14864, 3.18863, 1.50135),  # 5
    (-17.92609, 0.38264, None),
    (34.12808, 2.5509, 1.56026),
    (12.12313, 24.06446, None),
    (-14.29305, 3.82635, 1.56026),
    (-22.28283, 21.42547, None),  # 10
    (-27.18939, 3.82635, 1.56026),
    (170.60669, 2.8337, None),
    (-162.792, 8.29043, 1.50135),
    (-34.12808, 0.38264, None),
    (440.08937, 7.6527, 1.50135),  # 15
    (-74.57223, 0.38264, None),
    (80.06956, 8.92815, 1.50135),
    (-173.59835, 0.38264, None),
    (103.56958, 3.82635, 1.56026),
    (40.51639, 2.82213, None),  # 20
    (52.7521, 9.54037, 1.50135),
    (-399.12147, 0.38264, None),
    (39.38525, 8.95366, 1.50135),
    (147.66752, 0.38264, None),
    (23.82242, 8.55827, 1.50135),  # 25
    (39.53815, 0.38264, None),
    (15.89263, 8.7751, 1.56026),
    (28.1837, 9.87534, None),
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
