"""US7019910B2/table-3: microscope objective, 17 elements, 1.3333 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 1  # not given here
EPD = 2.3981

ROWS = [  # radius (0 is flat), thickness, index
    (17.768, 1.2, 1.508551),  # 1
    (-4.619, 0.05, None),
    (-5.143, 1.0, 1.468033),
    (3.303, 3.8, None),
    (-5.454, 3.1, 1.508551),  # 5
    (8.159, 1.21, None),
    (-48.002, 4.1, 1.468033),
    (-6.303, 0.1, None),
    (-50.602, 1.5, 1.508551),
    (8.036, 0.036, None),  # 10
    (8.036, 4.53, 1.468033),
    (-5.951, 0.1, None),
    (-5.869, 1.5, 1.508551),
    (-18.125, 0.1, None),
    (12.253, 3.35, 1.468033),  # 15
    (-10.0, 0.6, None),
    (-7.503, 1.5, 1.508551),
    (10.832, 0.035, None),
    (10.832, 4.18, 1.468033),
    (-8.472, 0.038, None),  # 20
    (-8.471, 1.5, 1.508551),
    (12.997, 0.2, None),
    (14.109, 4.15, 1.468033),
    (-9.42, 0.5, None),
    (7.481, 3.7, 1.468033),  # 25
    (-16.801, 0.031, None),
    (-16.8, 1.2, 1.508551),
    (3.881, 0.08, None),
    (3.904, 2.4, 1.468033),
    (25.318, 0.1, None),  # 30
    (2.877, 1.88, 1.468033),
    (4.485, 0.2, None),
    (1.302, 1.22, 1.508551),
    (1.302, 0.364, None),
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
