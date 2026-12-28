"""US4037934A/embodiment-3: microscope objective, 7 elements, 1 mm, NA 0.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.9

ROWS = [  # radius (0 is flat), thickness, index
    (-21.664, 0.759, 1.486),  # 1
    (-1.253, 0.173, 1.618),
    (-6.84, 0.518, None),
    (5.536, 0.38, 1.618),
    (-71.639, 0.069, None),  # 5
    (1.303, 1.07, 1.4339),
    (-1.723, 0.138, 1.74),
    (11.338, 0.155, None),
    (1.219, 0.414, 1.487),
    (10.335, 0.017, None),  # 10
    (0.604, 0.587, 1.774),
    (0.819, 0.094, None),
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
