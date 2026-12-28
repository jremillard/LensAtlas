"""US6801358B2/table-2: catadioptric microscope objective, 22 elements, 8.5701 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.304  # nm
STOP = 1  # not given here
EPD = 0.4285

ROWS = [  # radius (0 is flat), thickness, index
    (-101.014, 3.0, 1.560287),  # 1
    (25.381, 74.761, None),
    (-29.809, 5.0, 1.560287),
    (-31.309, 1.0, None),
    (183.355, 7.5, 1.560287),  # 5
    (-109.361, 0.5, None),
    (99.287, 7.0, 1.560287),
    (-250.439, 1.0, None),
    (50.01, 5.5, 1.560287),
    (118.693, 3.882, None),  # 10
    (-216.754, 4.0, 1.560287),
    (127.307, 44.956, None),
    (28.389, 24.0, 1.560287),
    (7.676, 0.683, None),
    (12.387, 3.0, 1.501235),  # 15
    (-10.095, 0.475, None),
    (-8.982, 5.497, 1.560287),
    (8.0, 0.093, None),
    (8.069, 3.0, 1.501235),
    (-9.002, 5.673, None),  # 20
    (0.0, 0.0, "mirror"),
    (0.0, -94.049, None),
    (60.16, -8.0, 1.560287),
    (158.201, -20.471, None),
    (34.636, -8.0, 1.560287),  # 25
    (65.45, 8.0, "mirror"),
    (34.636, 20.471, None),
    (158.201, 8.0, 1.560287),
    (60.16, 94.049, None),
    (0.0, 0.0, "mirror"),  # 30
    (0.0, -3.5, None),
    (0.0, -2.5, None),
    (-26.228, -2.5, 1.501235),
    (12.608, -0.102, None),
    (12.417, -9.995, 1.560287),  # 35
    (-34.27, -2.11, None),
    (70.277, -2.0, 1.501235),
    (25.599, -36.553, None),
    (-139.138, -7.0, 1.560287),
    (75.025, -63.911, None),  # 40
    (-347.832, -6.0, 1.560287),
    (-60.817, -6.0, None),
    (-125.144, -9.0, 1.560287),
    (146.61, -0.5, None),
    (-69.321, -9.0, 1.560287),  # 45
    (482.42, -0.5, None),
    (-44.275, -10.217, 1.560287),
    (-474.223, -0.5, None),
    (-19.707, -10.437, 1.560287),
    (-30.002, -18.25, None),  # 50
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
        if index == "mirror":
            sm.add_surface([radius, thickness, "REFL"])
        else:
            sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {}
out["bf"] = abs(float(lens.bfl))
print(json.dumps(out))
