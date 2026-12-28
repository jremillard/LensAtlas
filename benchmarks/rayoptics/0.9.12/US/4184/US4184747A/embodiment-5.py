"""US4184747A/embodiment-5: microscope objective, 8 elements, 1 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius (0 is flat), thickness, index
    (-1.2791, 0.2571, 1.62041),  # 1
    (5.1345, 1.0616, 1.72),
    (-2.1639, 4.4418, None),
    (4.087, 0.732, 1.4925),
    (-2.3318, 0.2252, 1.80741),  # 5
    (-20.6541, 0.0385, None),
    (2.3255, 0.8805, 1.4925),
    (-1.9544, 0.1969, 1.57501),
    (14.7577, 0.0243, None),
    (1.5447, 0.3783, 1.4925),  # 10
    (12.5765, 0.0243, None),
    (1.0892, 1.1176, 1.804),
    (0.6121, 0.1801, None),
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
