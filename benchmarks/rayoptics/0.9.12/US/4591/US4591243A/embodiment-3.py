"""US4591243A/embodiment-3: microscope objective, 11 elements, 1 mm, NA 0.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1

ROWS = [  # radius (0 is flat), thickness, index
    (-1.2426, 0.774, 1.726),  # 1
    (1.6017, 0.774, 1.78472),
    (-1.8581, 0.026, None),
    (222.3991, 0.276, 1.497),
    (-1.5201, 0.209, 1.71736),  # 5
    (3.3423, 1.189, None),
    (-9.972, 0.518, 1.74),
    (4.2614, 1.246, 1.497),
    (-3.6048, 0.339, None),
    (6.9004, 1.022, 1.6779),  # 10
    (-2.3314, 0.453, 1.6445),
    (2.824, 1.422, 1.43389),
    (-7.9819, 0.197, None),
    (4.0044, 0.727, 1.497),
    (-8.8889, 0.05, None),  # 15
    (2.2332, 0.662, 1.7725),
    (3.4901, 2.232, None),
    (0.0, 0.261, 1.523),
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
