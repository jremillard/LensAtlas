"""US4591243A/embodiment-4: microscope objective, 11 elements, 1 mm, NA 0.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1

ROWS = [  # radius (0 is flat), thickness, index
    (-1.1646, 0.699, 1.726),  # 1
    (1.8322, 0.725, 1.78472),
    (-1.8343, 0.026, None),
    (-18.8426, 0.341, 1.497),
    (-1.891, 0.183, 1.71636),  # 5
    (3.4543, 1.13, None),
    (-7.302, 0.469, 1.74),
    (4.4735, 1.198, 1.497),
    (-3.3165, 0.393, None),
    (6.105, 1.0, 1.6779),  # 10
    (-2.4542, 0.404, 1.6445),
    (2.8644, 1.374, 1.43389),
    (-7.47, 0.342, None),
    (3.8674, 0.678, 1.497),
    (-13.0111, 0.327, None),  # 15
    (2.2337, 0.663, 1.7725),
    (3.5714, 2.186, None),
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
