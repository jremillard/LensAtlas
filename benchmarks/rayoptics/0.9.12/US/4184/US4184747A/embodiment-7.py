"""US4184747A/embodiment-7: microscope objective, 8 elements, 1 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius (0 is flat), thickness, index
    (-1.2045, 0.1201, 1.6223),  # 1
    (4.4908, 0.6746, 1.72),
    (-1.8164, 3.9253, None),
    (3.3632, 0.6322, 1.4925),
    (-2.165, 0.2061, 1.80741),  # 5
    (-194.4296, 0.0346, None),
    (2.3253, 0.8565, 1.4925),
    (-1.6894, 0.3704, 1.58406),
    (-15.077, 0.0237, None),
    (1.2718, 0.4323, 1.4925),  # 10
    (7.1807, 0.0237, None),
    (0.9081, 0.8896, 1.8061),
    (0.5, 0.1594, None),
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
