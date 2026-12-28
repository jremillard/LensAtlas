"""US3902791A/table-ii: microscope objective, 6 elements, 4.58 mm, NA 0.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 6.0456

ROWS = [  # radius (0 is flat), thickness, index
    (16.51, 3.0, 1.54804),  # 1
    (-7.416, 1.5, 1.80784),
    (58.806, 8.66, None),
    (12.37, 3.5, 1.71687),
    (-5.99, 1.5, 1.80491),  # 5
    (79.707, 0.1, None),
    (6.707, 2.0, 1.78833),
    (36.05, 0.25, None),
    (3.885, 4.0, 1.78833),
    (2.424, 0.6607, None),  # 10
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
