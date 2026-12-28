"""US4280757A/embodiment-2: microscope objective, 8 elements, 1 mm, NA 0.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.3

ROWS = [  # radius (0 is flat), thickness, index
    (-10.1701, 0.2069, 1.50847),  # 1
    (0.9294, 0.6232, 1.43389),
    (-1.0474, 0.2094, 1.6425),
    (-2.3414, 2.0566, None),
    (2.1188, 0.6232, 1.43389),  # 5
    (-2.5315, 0.1745, 1.64769),
    (-3.3946, 0.0262, None),
    (1.3783, 0.4612, 1.497),
    (10.7611, 0.0125, None),
    (0.7913, 0.6484, 1.43389),  # 10
    (-1.7248, 0.3116, 1.64769),
    (0.92, 0.13183, None),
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
