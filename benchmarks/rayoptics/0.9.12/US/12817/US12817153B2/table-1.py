"""US12817153B2/table-1: catadioptric microscope objective, 13 elements, 2 mm, NA 0.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 266.0  # nm
STOP = 1  # a guess, see lens.md
EPD = 3.4013

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -2.8162, None),  # 1: stop
    (-4.7093, 1.0, 1.499683),
    (-21.8659, 0.5, None),
    (-4.0552, 1.25, 1.499683),
    (-3.5915, 0.3, None),  # 5
    (22.6886, 2.0, 1.499683),
    (-22.0537, 1.5, None),
    (-2.681, 1.25, 1.499683),
    (-5.3725, 1.5, None),
    (-5.0, 1.0, 1.499683),  # 10
    (188.3262, 45.9326, None),
    (-65.1573, -44.9326, "mirror"),
    (-464.8665, 45.871, "mirror"),
    (0.0, 16.5059, None),
    (9.2026, -15.3777, "mirror"),  # 15
    (24.0983, 15.3777, "mirror"),
    (0.0, 0.75, None),
    (24.3753, 1.5, 1.499683),
    (9.8029, 1.5, None),
    (10.6669, 3.0, 1.499683),  # 20
    (13.7748, 0.3, None),
    (6.556, 3.0, 1.499683),
    (6.9939, 0.3, None),
    (5.1001, 3.0, 1.499683),
    (7.4942, 2.8365, None),  # 25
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
        if index == "mirror":
            sm.add_surface([radius, thickness, "REFL"])
        else:
            sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {}
out["f"] = abs(float(lens.fl_obj))
out["bf"] = abs(float(lens.bfl))
print(json.dumps(out))
