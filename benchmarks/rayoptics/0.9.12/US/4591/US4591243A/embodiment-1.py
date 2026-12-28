"""US4591243A/embodiment-1: microscope objective, 11 elements, 1 mm, NA 0.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1

ROWS = [  # radius (0 is flat), thickness, index
    (-1.216, 0.719, 1.726),  # 1
    (1.6982, 0.745, 1.78472),
    (-1.8617, 0.026, None),
    (-32.062, 0.34, 1.497),
    (-1.6744, 0.183, 1.71736),  # 5
    (3.4885, 1.151, None),
    (-9.1009, 0.492, 1.74),
    (4.13, 1.203, 1.497),
    (-3.4966, 0.392, None),
    (6.1119, 1.02, 1.6779),  # 10
    (-2.41, 0.429, 1.6445),
    (2.7803, 1.396, 1.43389),
    (-7.4367, 0.392, None),
    (3.8062, 0.706, 1.497),
    (-10.9273, 0.052, None),  # 15
    (2.2539, 0.662, 1.7725),
    (3.4982, 2.206, None),
    (0.0, 0.262, 1.523),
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
