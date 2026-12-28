"""US9069182B2/embodiment-1: microscope tube lens, 6 elements, 180 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 22.5003

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 162.0, None),  # 1
    (40.155, 9.67, 1.497),
    (-328.499, 1.0, None),
    (88.849, 8.63, 1.48749),
    (-51.485, 8.02, 1.51633),  # 5
    (31.708, 13.631, None),
    (-29.997, 4.3, 1.65412),
    (-70.859, 35.335, None),
    (98.904, 7.2, 1.741),
    (-109.832, 2.084, None),  # 10
    (-57.015, 5.9, 1.72151),
    (-91.13, 109.232, None),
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
