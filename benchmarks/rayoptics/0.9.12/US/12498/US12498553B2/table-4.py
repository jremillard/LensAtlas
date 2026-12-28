"""US12498553B2/table-4: microscope objective, 17 elements, 3.32 mm, NA 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 9.296

ROWS = [  # radius (0 is flat), thickness, index
    (7.944, 5.67, 1.8548),  # 1
    (140.078, 1.7, 1.9165),
    (4.355, 3.72, None),
    (-3.733, 4.95, 1.8548),
    (97.965, 5.41, 1.788),  # 5
    (-8.628, 0.2, None),
    (-21.613, 1.44, 1.816),
    (-407.881, 5.17, 1.4388),
    (-8.768, 0.85, 1.6127),
    (-13.721, 0.2, None),  # 10
    (88.353, 5.75, 1.5691),
    (-10.681, 0.85, 1.788),
    (-86.174, 0.2, None),
    (32.984, 2.0, 1.7558),
    (150.0, 0.2, None),  # 15
    (14.005, 8.21, 1.4339),
    (-15.708, 0.85, 1.6541),
    (50.111, 0.2, None),
    (11.034, 7.0, 1.4388),
    (-20.636, 1.0, 1.6127),  # 20
    (106.359, 0.2, None),
    (10.543, 3.31, 1.5932),
    (48.28, 0.2, None),
    (3.613, 3.94, 1.9538),
    (1.609, 0.5, 1.5182),  # 25
    (0.0, 0.05, 1.5148),
    (0.0, 0.17, 1.5244),
    (0.0, 0.1, 1.5148),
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
