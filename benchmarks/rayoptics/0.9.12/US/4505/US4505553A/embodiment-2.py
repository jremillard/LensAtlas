"""US4505553A/embodiment-2: microscope objective, 11 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.125022

ROWS = [  # radius (0 is flat), thickness, index
    (-2.3622, 0.4837, 1.762),  # 1
    (2.1018, 1.1751, 1.84666),
    (-19.0479, 1.5667, None),
    (44.0658, 0.47, 1.6968),
    (2.778, 2.701, 1.43389),  # 5
    (-2.7783, 0.5288, 1.6134),
    (-5.2938, 0.0588, None),
    (8.7579, 1.4576, 1.43389),
    (-8.7564, 0.0588, None),
    (4.7338, 2.3913, 1.43389),  # 10
    (-5.0227, 0.8965, 1.65412),
    (2.9515, 2.1552, 1.617),
    (-7.684, 0.0588, None),
    (2.5702, 1.1507, 1.497),
    (4.5203, 0.0459, None),  # 15
    (1.0734, 1.2473, 1.60311),
    (0.8353, 0.3381, None),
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
