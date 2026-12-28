"""US3572902A/table: microscope objective, 10 elements, 4.2 mm, NA 0.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here
EPD = 7.1374

ROWS = [  # radius (0 is flat), thickness, index
    (25.7, 1.0, 1.487),  # 1
    (7.84, 3.0, 1.434),
    (-6.49, 1.0, 1.617),
    (224.0, 0.2, None),
    (15.5, 1.5, 1.434),  # 5
    (111.0, 13.0, None),
    (-43.6, 2.2, 1.434),
    (-4.99, 0.8, 1.613),
    (-12.6, 0.1, None),
    (7.71, 1.6, 1.434),  # 10
    (-29.5, 0.19, None),
    (3.88, 2.1, 1.434),
    (-47.6, 0.4, 1.613),
    (14.4, 0.05, None),
    (2.21, 2.8, 1.486),  # 15
    (1.26, 0.209, None),
    (0.0, 0.17, 1.5229),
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
