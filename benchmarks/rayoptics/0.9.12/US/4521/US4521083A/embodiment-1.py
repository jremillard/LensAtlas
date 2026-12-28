"""US4521083A/embodiment-1: microscope objective, 10 elements, 1 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.8

ROWS = [  # radius (0 is flat), thickness, index
    (-0.809, 0.4448, 1.53172),  # 1
    (24.911, 0.278, 1.78472),
    (-1.18, 0.1101, None),
    (0.65, 0.3558, 1.497),
    (-19.856, 0.1001, 1.68893),  # 5
    (0.505, 0.4003, None),
    (-0.5, 0.1001, 1.71736),
    (2.582, 0.4337, 1.497),
    (-0.79, 0.0111, None),
    (2.075, 0.2113, 1.6968),  # 10
    (1.277, 0.5449, 1.497),
    (-1.442, 0.0167, None),
    (1.639, 0.2446, 1.497),
    (22.781, 0.0111, None),
    (1.134, 0.1668, 1.5927),  # 15
    (1.74, 1.334, None),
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
