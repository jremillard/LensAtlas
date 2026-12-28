"""US7019910B2/table-4: microscope objective, 19 elements, 1.3333 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 1  # not given here
EPD = 2.3966

ROWS = [  # radius (0 is flat), thickness, index
    (17.902, 1.7, 1.508551),  # 1
    (-3.5153, 0.05, None),
    (-5.0394, 1.0, 1.468033),
    (1.7885, 5.8, None),
    (35.5321, 1.0, 1.508551),  # 5
    (6.9364, 0.05, None),
    (6.0687, 2.8, 1.468033),
    (-4.1771, 0.3, None),
    (-3.787, 1.0, 1.508551),
    (11.6312, 1.9, None),  # 10
    (-897.4094, 4.7, 1.468033),
    (-6.904, 0.1, None),
    (-93.5331, 1.5, 1.508551),
    (9.4168, 0.02, None),
    (9.4168, 3.3, 1.468033),  # 15
    (-20.3658, 0.2, None),
    (140.7178, 1.5, 1.508551),
    (8.5251, 0.02, None),
    (8.5251, 4.1, 1.468033),
    (-11.8848, 0.2, None),  # 20
    (-15.6216, 1.5, 1.508551),
    (7.887, 0.02, None),
    (7.887, 3.0, 1.468033),
    (-101.2944, 0.2, None),
    (12.9844, 3.0, 1.468033),  # 25
    (-9.8461, 0.02, None),
    (-9.8461, 1.5, 1.508551),
    (64.0972, 0.4, None),
    (6.828, 2.8, 1.468033),
    (-12.1721, 0.02, None),  # 30
    (-12.1721, 1.2, 1.508551),
    (10.7848, 0.1, None),
    (3.2531, 2.2, 1.468033),
    (-27.0607, 0.02, None),
    (-27.0607, 0.7, 1.508551),  # 35
    (5.4908, 0.1, None),
    (0.95, 0.96, 1.508551),
    (1.007, 0.42, None),
]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {}
out["f"] = float(lens.fl_obj)
out["bf"] = float(lens.bfl)
print(json.dumps(out))
