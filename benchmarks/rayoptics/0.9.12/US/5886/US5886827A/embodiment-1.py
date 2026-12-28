"""US5886827A/embodiment-1: microscope objective, 10 elements, 2 mm, NA 1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here
EPD = 4.9999

ROWS = [  # radius (0 is flat), thickness, index
    (-8.243, 0.65, 1.6129),  # 1
    (9.153, 10.384, None),
    (-84.45, 7.0, 1.8607),
    (-17.22, 15.615, None),
    (15.106, 4.65, 1.4339),  # 5
    (-109.01, 1.15, 1.6716),
    (11.424, 6.4, 1.4339),
    (-22.31, 0.1, None),
    (23.312, 1.25, 1.8607),
    (9.334, 4.25, 1.4342),  # 10
    (117.99, 1.445, None),
    (12.0, 2.65, 1.5691),
    (22.68, 0.1, None),
    (6.454, 2.9, 1.5691),
    (9.491, 0.1, None),  # 15
    (3.454, 5.045, 1.5932),
    (0.0, 0.21, 1.515),
    (0.0, 0.17, 1.5222),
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
