"""US4251131A/embodiment-1: microscope objective, 6 elements, 1 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.6

ROWS = [  # radius (0 is flat), thickness, index
    (2.7881, 0.6339, 1.5119),  # 1
    (-1.637, 0.2102, 1.67003),
    (0.0, 1.3458, None),
    (1.0905, 0.6271, 1.48656),
    (-1.3864, 0.2068, 1.74077),  # 5
    (4.3437, 0.0339, None),
    (1.1285, 0.2244, 1.7865),
    (2.7024, 0.017, None),
    (0.6122, 0.5525, 1.81554),
    (1.0407, 0.12697, None),  # 10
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
