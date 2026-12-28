"""US7136229B2/embodiment-3: stereo microscope objective, 5 elements, 78.2 mm, NA 0.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given here
EPD = 47.311

ROWS = [  # radius (0 is flat), thickness, index
    (-31.395, 4.0, 1.658),  # 1
    (-91.071, 1.2, None),
    (-91.729, 13.0, 1.4985),
    (-40.098, 0.15, None),
    (208.35, 13.0, 1.4985),  # 5
    (-67.313, 0.15, None),
    (80.011, 12.0, 1.4985),
    (-175.086, 2.49, None),
    (-95.031, 4.0, 1.7162),
    (-494.088, 81.8, None),  # 10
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
