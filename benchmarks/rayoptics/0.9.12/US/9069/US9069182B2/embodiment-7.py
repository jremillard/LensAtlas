"""US9069182B2/embodiment-7: microscope tube lens, 6 elements, 180 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 112.0, None),  # 1
    (91.726, 5.25, 1.43875),
    (-129.825, 1.0, None),
    (28.474, 8.95, 1.497),
    (0.0, 6.29, 1.51633),  # 5
    (21.709, 11.967, None),
    (-52.914, 4.0, 1.6134),
    (0.0, 29.782, None),
    (88.05, 5.0, 1.741),
    (-306.532, 1.656, None),  # 10
    (-65.861, 4.6, 1.74),
    (-88.37, 102.586, None),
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
