"""US4184747A/embodiment-4: microscope objective, 8 elements, 1 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius (0 is flat), thickness, index
    (-1.2908, 0.252, 1.62041),  # 1
    (4.5524, 1.0526, 1.72),
    (-2.1927, 4.4228, None),
    (4.0719, 0.733, 1.4925),
    (-2.3197, 0.2302, 1.80741),  # 5
    (-18.3419, 0.0383, None),
    (2.3008, 0.8866, 1.4925),
    (-1.9633, 0.2086, 1.57501),
    (13.582, 0.0007, None),
    (1.5303, 0.3884, 1.4925),  # 10
    (11.9453, 0.0053, None),
    (1.1004, 1.1216, 1.804),
    (0.6123, 0.1793, None),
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
