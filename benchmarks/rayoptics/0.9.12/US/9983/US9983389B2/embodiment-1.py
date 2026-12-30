"""Camera lens, 7 elements, 1.91 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.095  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.001831003, -0.0003217512, 2.549459e-05, -1.006344e-06, 1.5888e-08),
    4: (-1.0, 0.004787824, 0.0002620185, -0.0001585471, 2.794546e-05, -1.452945e-06),
    7: (0.0, -0.0002686071, 2.524613e-05, -3.57246e-06, 0.0, 0.0),
    8: (0.0, 0.0007391219, 5.583116e-06, -2.282075e-06, 0.0, 0.0),
    14: (0.0, -0.002943548, 4.49706e-05, -1.260481e-06, 0.0, 0.0),
    15: (0.0, 0.001399891, -0.0001114917, 4.880255e-06, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.441, 0.8, 1.835),  # 1
    (4.967, 2.12, None),
    (12.233, 0.75, 1.74),
    (3.016, 3.05, None),
    (-4.55, 2.3, 1.804),  # 5
    (-10.0, 0.58, None),
    (6.615, 1.9, 1.805),
    (-13.478, 1.4, None),
    (0.0, 0.11, 1.511),
    (0.0, 1.8, None),  # 10
    (5.196, 2.2, 1.618),
    (-3.5, 0.45, 1.847),
    (7.906, 0.75, None),
    (5.025, 2.8, 1.689),
    (-8.064, 1.81, None),  # 15
    (0.0, 0.5, 1.517),
    (0.0, 0.52, None),  # 17
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
