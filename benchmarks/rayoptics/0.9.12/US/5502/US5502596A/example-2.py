"""US5502596A/example-2: microscope objective, 13 elements, 4.5 mm, NA 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 9

ROWS = [  # radius (0 is flat), thickness, index
    (11.548, 4.0001, 1.7865),  # 1
    (-15.8403, 1.0011, 1.50847),
    (5.6613, 5.5936, None),
    (-3.8298, 2.82, 1.50847),
    (14.358, 7.7481, 1.43875),  # 5
    (-7.8936, 0.4, None),
    (36.723, 1.0, 1.51633),
    (11.4926, 5.5, 1.43875),
    (-15.1902, 0.2, None),
    (34.3387, 1.0, 1.52944),  # 10
    (9.5103, 6.8, 1.43875),
    (-7.8375, 1.0, 1.6134),
    (427.9076, 0.201, None),
    (8.9533, 2.8, 1.497),
    (174.4681, 0.2, None),  # 15
    (5.3748, 2.6, 1.56907),
    (11.564, 0.2, None),
    (4.2001, 3.2, 1.7865),
    (1.079, 0.7, 1.51633),
    (0.0, 0.16, 1.51548),  # 20
    (0.0, 0.17, 1.523),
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
