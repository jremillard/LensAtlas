"""US6822805B2/data-2: microscope objective, 18 elements, 1.8 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 1  # not given here
EPD = 3.2393

ROWS = [  # radius (0 is flat), thickness, index
    (2.499, 2.69, 1.508551),  # 1
    (2.331, 0.7, None),
    (-2.524, 0.66, 1.508551),
    (2.802, 5.61, None),
    (-426.779, 2.17, 1.468033),  # 5
    (-4.065, 0.58, None),
    (-3.202, 1.01, 1.508551),
    (16.068, 0.2, None),
    (17.407, 2.75, 1.468033),
    (-8.11, 0.1, None),  # 10
    (9.505, 3.98, 1.468033),
    (-8.284, 0.5, None),
    (-6.914, 1.0, 1.508551),
    (11.515, 0.1, None),
    (10.956, 4.57, 1.468033),  # 15
    (-8.06, 0.2, None),
    (-7.96, 1.0, 1.508551),
    (14.294, 0.1, None),
    (13.042, 4.14, 1.468033),
    (-10.64, 0.1, None),  # 20
    (32.287, 1.0, 1.508551),
    (6.97, 0.2, None),
    (7.044, 4.39, 1.468033),
    (-10.47, 0.2, None),
    (-9.989, 0.96, 1.508551),  # 25
    (257.297, 0.1, None),
    (11.119, 0.9, 1.508551),
    (4.649, 0.5, None),
    (5.421, 2.58, 1.468033),
    (-43.577, 0.1, None),  # 30
    (6.48, 1.74, 1.468033),
    (12.12, 0.1, None),
    (3.752, 1.83, 1.468033),
    (6.943, 0.1, None),
    (1.909, 1.87, 1.508551),  # 35
    (4.682, 0.27, None),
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
