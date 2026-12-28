"""US4184747A/embodiment-2: microscope objective, 8 elements, 1 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius (0 is flat), thickness, index
    (-1.3126, 0.2486, 1.61484),  # 1
    (4.6592, 1.0278, 1.72),
    (-2.2353, 4.2798, None),
    (5.4291, 0.6823, 1.4925),
    (-2.4781, 0.2415, 1.8074),  # 5
    (-11.9166, 0.0373, None),
    (2.1959, 0.8817, 1.43389),
    (-2.1418, 0.2369, 1.57501),
    (-225.0088, 0.0263, None),
    (1.5078, 0.4025, 1.4925),  # 10
    (7.9397, 0.0258, None),
    (1.0928, 1.1273, 1.804),
    (0.6174, 0.1775, None),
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
