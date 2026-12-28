"""US7136229B2/embodiment-1: stereo microscope objective, 5 elements, 78.2 mm, NA 0.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given here
EPD = 47.284

ROWS = [  # radius (0 is flat), thickness, index
    (-30.068, 4.0, 1.5608),  # 1
    (112.672, 0.8, None),
    (127.098, 17.03, 1.6225),
    (-44.344, 0.48, None),
    (143.238, 13.02, 1.4879),  # 5
    (-74.99, 0.15, None),
    (78.302, 10.86, 1.4879),
    (-160.797, 2.05, None),
    (-95.031, 4.0, 1.7545),
    (546.349, 80.0, None),  # 10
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
