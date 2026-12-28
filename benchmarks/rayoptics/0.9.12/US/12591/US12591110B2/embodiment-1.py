"""US12591110B2/embodiment-1: microscope objective, 4 elements, 99.995 mm, NA 0.055. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 10.9995

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.01, None),  # 1
    (22.271, 2.86, 1.4378),
    (-22.271, 1.15, None),
    (-20.332, 3.0, 1.6921),
    (-42.808, 21.09, None),  # 5
    (-61.548, 4.47, 1.5182),
    (13.183, 27.85, None),
    (64.06, 3.0, 1.497),
    (-31.371, 29.073, None),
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
