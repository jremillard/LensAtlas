"""US7050223B1/table-3: microscope objective, 18 elements, 1.33 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 1  # not given here
EPD = 2.4

ROWS = [  # radius (0 is flat), thickness, index
    (9.3744, 1.7, 1.508551),  # 1
    (-3.095, 1.01, 1.468033),
    (3.4258, 8.0, None),
    (-8.5312, 1.0, 1.508551),
    (3.8598, 2.32, 1.468033),  # 5
    (-2.8129, 1.0, 1.508551),
    (6.0761, 2.1332, None),
    (-70.4961, 1.5, 1.508551),
    (12.5815, 2.5, 1.468033),
    (-12.4177, 0.2, None),  # 10
    (36.7659, 2.5, 1.468033),
    (-9.4897, 0.1, None),
    (-97.3172, 1.5, 1.508551),
    (8.8498, 4.52, 1.468033),
    (-8.4487, 1.5, 1.508551),  # 15
    (-45.5404, 0.2, None),
    (13.2977, 3.91, 1.468033),
    (-11.0395, 1.5, 1.508551),
    (6.0823, 4.01, 1.468033),
    (-18.3192, 0.4, None),  # 20
    (5.7651, 4.01, 1.468033),
    (-7.1597, 1.2, 1.508551),
    (4.1758, 0.1, None),
    (2.5872, 1.783, 1.468033),
    (12.0535, 0.1, None),  # 25
    (1.0795, 1.0168, 1.508551),
    (1.0391, 0.3978, None),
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
