"""US12724254B2/embodiment-1: microscope objective, 5 elements, 133.2 mm, NA 0.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 15.9836

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (18.189, 5.02, 1.4378),
    (-27.749, 1.11, None),
    (-25.439, 1.0, 1.7292),
    (-100.395, 23.07, None),  # 5
    (-80.931, 1.34, 1.6477),
    (-34.573, 2.03, None),
    (-13.703, 1.0, 1.7725),
    (896.557, 36.11, None),
    (58.456, 2.95, 1.7433),  # 10
    (-148.914, 24.918, None),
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
