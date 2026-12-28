"""US7869132B2/table-7: microscope objective, 13 elements, 7.194 mm, NA 1.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 15.1074

ROWS = [  # radius (0 is flat), thickness, index
    (26.9715, 3.8, 1.673),  # 1
    (-74.4613, 7.1445, None),
    (23.2465, 2.2, 1.6134),
    (9.2881, 4.1814, None),
    (-6.1579, 2.1621, 1.741),  # 5
    (33.5963, 10.2751, 1.497),
    (-10.0655, 0.9043, None),
    (26.8938, 1.9, 1.741),
    (11.0022, 9.8737, 1.43875),
    (-13.6682, 1.9, 1.6134),  # 10
    (-54.4017, 0.6008, None),
    (19.0013, 5.3738, 1.43875),
    (0.0, 2.1, 1.673),
    (13.6493, 7.9915, 1.497),
    (-33.8822, 0.3797, None),  # 15
    (17.9499, 5.0, 1.56907),
    (-74.2279, 0.8371, None),
    (7.0187, 6.3714, 1.7725),
    (5.2326, 0.92, 1.45852),
    (0.0, 1.7506, 1.33422),  # 20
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
