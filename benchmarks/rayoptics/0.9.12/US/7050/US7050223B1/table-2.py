"""US7050223B1/table-2: microscope objective, 16 elements, 1.33 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 1  # not given here
EPD = 2.4

ROWS = [  # radius (0 is flat), thickness, index
    (-5.6344, 1.0, 1.468033),  # 1
    (2.76, 1.8, 1.508551),
    (-16.0258, 8.7871, None),
    (-15.8712, 1.0, 1.508551),
    (6.5982, 2.3, 1.468033),  # 5
    (-3.2133, 1.0, 1.508551),
    (4.8385, 2.5134, None),
    (13.7614, 5.0, 1.468033),
    (-8.6308, 0.3, None),
    (-53.0171, 1.5, 1.508551),  # 10
    (7.1436, 4.5, 1.468033),
    (-5.9362, 1.5, 1.508551),
    (-28.4123, 0.3, None),
    (11.1917, 3.5, 1.468033),
    (-7.8911, 1.5, 1.508551),  # 15
    (5.4344, 3.9, 1.468033),
    (-19.0418, 0.3, None),
    (5.4508, 4.0, 1.468033),
    (-6.4887, 1.2, 1.508551),
    (5.499, 0.13, None),  # 20
    (2.5295, 1.7655, 1.468033),
    (13.2322, 0.1, None),
    (0.922, 0.82, 1.508551),
    (0.798, 0.4715, None),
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
