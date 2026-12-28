"""US4208099A/embodiment-5: microscope objective, 8 elements, 1 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius (0 is flat), thickness, index
    (-1.183, 0.2986, 1.6134),  # 1
    (80.2098, 0.9124, 1.7495),
    (-1.934, 4.0024, None),
    (4.3063, 0.6292, 1.497),
    (-1.6468, 0.242, 1.7847),  # 5
    (15.9252, 0.0339, None),
    (2.7742, 0.9526, 1.497),
    (-1.4761, 0.3555, 1.5213),
    (-3.4827, 0.0242, None),
    (1.7216, 0.5324, 1.497),  # 10
    (3.4741, 0.0242, None),
    (0.9712, 1.1268, 1.78472),
    (0.5879, 0.1629, None),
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
