"""US7050223B1/table-4: microscope objective, 16 elements, 1.33 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 1  # not given here
EPD = 2.3984

ROWS = [  # radius (0 is flat), thickness, index
    (17.902, 1.7, 1.508551),  # 1
    (-2.557, 1.01, 1.468033),
    (3.58, 7.8, None),
    (-57.986, 1.0, 1.508551),
    (5.786, 2.32, 1.468033),  # 5
    (-3.579, 1.0, 1.508551),
    (5.502, 2.975, None),
    (19.519, 4.4, 1.468033),
    (-8.415, 0.1, None),
    (-124.013, 1.5, 1.508551),  # 10
    (8.159, 4.72, 1.468033),
    (-6.734, 1.5, 1.508551),
    (-27.187, 0.2, None),
    (13.463, 3.91, 1.468033),
    (-8.303, 1.5, 1.508551),  # 15
    (6.084, 4.31, 1.468033),
    (-16.011, 0.4, None),
    (6.669, 4.16, 1.468033),
    (-6.883, 1.2, 1.508551),
    (6.503, 0.1, None),  # 20
    (3.003, 2.1, 1.468033),
    (17.643, 0.1, None),
    (1.302, 1.22, 1.508551),
    (1.302, 0.3616, None),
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
