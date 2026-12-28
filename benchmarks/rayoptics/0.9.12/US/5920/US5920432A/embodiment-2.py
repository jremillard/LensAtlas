"""US5920432A/embodiment-2: microscope objective, 10 elements, 10 mm, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 15

ROWS = [  # radius (0 is flat), thickness, index
    (-14.178, 2.55, 1.48749),  # 1
    (22.032, 4.75, 1.57501),
    (-25.289, 16.3, None),
    (0.0, 3.9, 1.48563),
    (-20.659, 1.0, 1.57501),  # 5
    (23.972, 5.3, 1.43388),
    (-34.552, 0.2, None),
    (21.475, 7.1, 1.43388),
    (-19.711, 1.0, 1.62044),
    (-160.96, 1.85, None),  # 10
    (16.144, 4.5, 1.48563),
    (199.845, 2.7, None),
    (7.402, 3.9, 1.603),
    (13.538, 5.0, 1.45847),
    (5.827, 1.427, None),  # 15
    (0.0, 0.17, 1.52216),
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
out["bf"] = float(lens.bfl)
print(json.dumps(out))
