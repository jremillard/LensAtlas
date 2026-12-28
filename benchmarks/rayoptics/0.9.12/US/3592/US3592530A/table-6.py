"""US3592530A/table-6: microscope objective, 6 elements, 6.99 mm, NA 0.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given here
EPD = 6.9875

ROWS = [  # radius (0 is flat), thickness, index
    (-11.32, 1.2, 1.67764),  # 1
    (-17.6, 0.3, None),
    (0.0, 1.5, 1.57486),
    (-23.392, 30.3, None),
    (10.55, 2.2, 1.57086),  # 5
    (-10.55, 0.9, 1.79192),
    (211.88, 0.2, None),
    (7.877, 1.65, 1.57125),
    (43.29, 0.3, None),
    (5.05, 6.0, 1.57125),  # 10
    (3.03, 0.594, None),
    (0.0, 0.17, 1.52491),
    (0.0, 0.0, None),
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
