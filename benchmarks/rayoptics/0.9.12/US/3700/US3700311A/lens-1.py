"""US3700311A/lens-1: microscope objective, 14 elements, 1.8277 mm, NA 1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.75202

ROWS = [  # radius (0 is flat), thickness, index
    (7.675, 2.5, 1.78446),  # 1
    (-7.675, 1.0, 1.78833),
    (3.376, 1.796, None),
    (-4.8, 4.2, 1.72029),
    (-10.831, 0.1, None),  # 5
    (10.831, 1.2, 1.66983),
    (10.831, 3.8, 1.43381),
    (-10.831, 0.1, None),
    (-26.265, 1.2, 1.72029),
    (10.831, 4.3, 1.43381),  # 10
    (-9.3, 0.1, None),
    (13.452, 4.1, 1.43381),
    (-6.925, 1.2, 1.65002),
    (22.77, 0.1, None),
    (7.675, 4.7, 1.43381),  # 15
    (-7.675, 1.2, 1.72029),
    (-14.49, 0.3, None),
    (6.18, 2.04, 1.78833),
    (11.187, 0.02, None),
    (2.788, 2.92, 1.96028),  # 20
    (1.6535, 0.53, 1.517),
    (0.0, 0.37005, 1.515),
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
