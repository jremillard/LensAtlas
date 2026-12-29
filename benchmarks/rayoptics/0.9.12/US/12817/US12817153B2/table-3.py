"""US12817153B2/table-3: catadioptric microscope objective, 14 elements, 4 mm, NA 0.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 266.0  # nm
STOP = 1  # a guess, see lens.md
EPD = 6.7994

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -11.4599, None),  # 1: stop
    (-27.3275, 1.5, 1.462093),
    (21.7583, 0.3, None),
    (9.798, 2.0, 1.462093),
    (166.5108, 0.3, None),  # 5
    (11.0026, 1.5, 1.462093),
    (5.3258, 1.0, None),
    (9.4444, 2.0, 1.462093),
    (-297.114, 1.0, None),
    (-12.9923, 2.0, 1.462093),  # 10
    (7.5526, 3.5, None),
    (0.0, 44.2298, None),
    (-93.4493, 2.0, 1.462093),
    (-100.792, -2.0, "mirror"),
    (-93.4493, -44.2298, None),  # 15
    (117.0665, -2.0, 1.462093),
    (119.3819, 2.0, "mirror"),
    (117.0665, 44.2298, None),
    (0.0, 3.0, None),
    (-4.5866, 2.0, 1.462093),  # 20
    (-4.8592, 0.3, None),
    (29.7879, 5.0, 1.462093),
    (25.1555, 3.7361, None),
    (27.5887, 11.1545, 1.462093),
    (10.3315, -11.1545, "mirror"),  # 25
    (27.5887, -3.7361, None),
    (25.1555, -5.0, 1.462093),
    (29.7879, 5.0, "mirror"),
    (25.1555, 3.7361, None),
    (27.5887, 11.1545, 1.462093),  # 30
    (0.0, 1.0, 1.462093),
    (59.663, 1.2952, None),
    (68.9668, 2.9583, 1.462093),
    (23.8908, 0.3, None),
    (11.4319, 6.0, 1.462093),  # 35
    (20.2442, 6.7534, None),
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
