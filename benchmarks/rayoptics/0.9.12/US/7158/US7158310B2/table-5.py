"""US7158310B2/table-5: microscope objective, 9 elements, 18 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius (0 is flat), thickness, index
    (17.1112, 3.238, 1.497),  # 1
    (0.0, 0.13, None),
    (10.794, 4.0903, 1.43875),
    (-116.2141, 3.5673, 1.51633),
    (5.4188, 5.511, None),  # 5
    (-7.4855, 1.8214, 1.55836),
    (10.9268, 3.6935, 1.43875),
    (-9.3475, 5.4744, None),
    (0.0, 3.6235, 1.43875),
    (-11.1707, 1.11, None),  # 10
    (18.9259, 4.1851, 1.56907),
    (-177.085, 0.2125, None),
    (7.1299, 3.0905, 1.497),
    (-71.8587, 2.982, 1.673),
    (5.9965, 3.949, None),  # 15
    (0.0, 0.17, 1.521),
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
out["bf"] = float(lens.bfl)
print(json.dumps(out))
