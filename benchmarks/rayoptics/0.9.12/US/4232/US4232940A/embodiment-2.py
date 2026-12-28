"""US4232940A/embodiment-2: microscope objective, 13 elements, 1 mm, NA 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.8

ROWS = [  # radius (0 is flat), thickness, index
    (-3.1153, 1.0749, 1.50378),  # 1
    (3.8859, 1.4553, 1.78472),
    (-17.8007, 5.0362, None),
    (-3.5664, 0.6039, 1.6134),
    (4.9215, 2.2343, 1.43389),  # 5
    (-3.2778, 0.0242, None),
    (204.4505, 0.6039, 1.6134),
    (3.9752, 2.5362, 1.43389),
    (-3.4432, 0.6039, 1.6134),
    (-8.2802, 0.465, None),  # 10
    (5.6027, 3.2609, 1.43389),
    (-4.3237, 0.6039, 1.74),
    (6.1582, 2.965, 1.755),
    (-7.4885, 0.0121, None),
    (3.4239, 1.5278, 1.72342),  # 15
    (6.7476, 0.0121, None),
    (1.6661, 1.7271, 1.883),
    (0.471, 0.4348, 1.51742),
    (0.0, 0.18538, 1.515),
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
