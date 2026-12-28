"""US4184747A/embodiment-3: microscope objective, 8 elements, 1 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius (0 is flat), thickness, index
    (-1.2984, 0.2558, 1.62041),  # 1
    (4.3117, 1.0591, 1.72),
    (-2.2152, 4.445, None),
    (4.1418, 0.737, 1.4925),
    (-2.3097, 0.2345, 1.80741),  # 5
    (-18.3411, 0.0386, None),
    (2.3135, 0.8902, 1.4925),
    (-1.9565, 0.2111, 1.57501),
    (16.4591, 0.0015, None),
    (1.5183, 0.3882, 1.4925),  # 10
    (10.8395, 0.0057, None),
    (1.109, 1.1255, 1.804),
    (0.6138, 0.1787, None),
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
