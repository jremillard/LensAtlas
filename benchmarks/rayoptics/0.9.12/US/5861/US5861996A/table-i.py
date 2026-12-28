"""US5861996A/table-i: microscope objective, 12 elements, 3.33 mm, NA 0.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.661

ROWS = [  # radius (0 is flat), thickness, index
    (-9.4, 1.5, 1.60311),  # 1
    (5.99, 3.0, 1.60342),
    (-20.31, 20.0, None),
    (-27.51, 3.0, 1.552),
    (10.85, 5.5, 1.43388),  # 5
    (-13.0, 0.1, None),
    (227.92, 4.0, 1.50137),
    (-11.36, 1.5, 1.6968),
    (-101.56, 2.0, None),
    (17.9, 5.0, 1.43388),  # 10
    (-13.74, 1.0, 1.60342),
    (-282.79, 0.1, None),
    (12.45, 6.0, 1.49782),
    (-12.45, 1.0, 1.552),
    (161.47, 0.2, None),  # 15
    (9.2, 3.0, 1.49782),
    (40.42, 0.2, None),
    (3.9, 4.75, 1.60311),
    (2.32, 0.85, None),
    (0.0, 0.17, 1.522),  # 20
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
