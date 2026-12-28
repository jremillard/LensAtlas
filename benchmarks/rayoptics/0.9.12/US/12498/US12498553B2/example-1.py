"""US12498553B2/example-1: microscope objective, 17 elements, 3.34 mm, NA 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 9.352

ROWS = [  # radius (0 is flat), thickness, index
    (9.674, 8.08, 1.8548),  # 1
    (-163.784, 2.35, 1.9165),
    (4.379, 2.07, None),
    (-3.696, 3.31, 1.8548),
    (10.069, 5.85, 1.8503),  # 5
    (-7.922, 0.2, None),
    (-18.433, 1.0, 1.816),
    (20.439, 5.15, 1.4388),
    (-7.252, 1.0, 1.6127),
    (-15.433, 0.2, None),  # 10
    (34.254, 1.73, 1.6129),
    (165.025, 0.2, None),
    (89.209, 5.51, 1.5691),
    (-9.945, 1.0, 1.788),
    (-22.204, 0.2, None),  # 15
    (12.905, 8.26, 1.4339),
    (-14.722, 1.75, 1.6541),
    (33.64, 0.2, None),
    (10.917, 6.96, 1.4388),
    (-15.775, 1.0, 1.6127),  # 20
    (-78.562, 0.2, None),
    (15.393, 2.85, 1.5932),
    (238.272, 0.2, None),
    (3.49, 3.99, 1.9538),
    (1.801, 0.48, 1.5182),  # 25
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
