"""US4166674A/embodiment-5: microscope objective, 6 elements, 1 mm, NA 0.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.26

ROWS = [  # radius (0 is flat), thickness, index
    (0.9477, 0.0864, 1.62041),  # 1
    (-2.1861, 0.0214, None),
    (0.3215, 0.1094, 1.497),
    (-1.3593, 0.3226, 1.6668),
    (0.1427, 0.1372, None),  # 5
    (-0.1665, 0.0249, 1.6134),
    (0.662, 0.0719, 1.762),
    (-0.2984, 0.0072, None),
    (1.5332, 0.0788, 1.755),
    (-0.4378, 0.4327, None),  # 10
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
