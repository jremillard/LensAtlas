"""US4251131A/embodiment-3: microscope objective, 6 elements, 1 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.6

ROWS = [  # radius (0 is flat), thickness, index
    (2.9949, 0.6337, 1.50137),  # 1
    (-1.4548, 0.2076, 1.6134),
    (-260.9195, 1.3446, None),
    (1.1258, 0.6266, 1.497),
    (-1.3402, 0.2066, 1.71736),  # 5
    (3.7298, 0.0339, None),
    (1.007, 0.2236, 1.6935),
    (2.8716, 0.0169, None),
    (0.6238, 0.5522, 1.804),
    (1.0329, 0.12378, None),  # 10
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
