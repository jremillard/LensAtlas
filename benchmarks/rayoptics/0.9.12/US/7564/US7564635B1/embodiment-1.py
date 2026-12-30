"""Miniature camera lens, 3 elements, 2.62 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.181882, 0.0860233, -0.0150472, 0.47595, 0.0, 0.0),
    3: (36.0023, 0.00525618, -0.502195, 2.79215, -7.90842, 0.0),
    4: (-0.610384, 0.400551, 0.47588, -1.4356, 8.16882, -8.56322),
    5: (-0.924869, -0.0663351, 0.230581, 0.525284, 0.546476, -0.842492),
    6: (-7.88241, -0.103925, 0.0966128, -0.0434932, 0.00144641, 0.00180807),
    7: (-6.45929, -0.187211, 0.110788, -0.0433451, 0.00610503, -0.000348397),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.097, None),  # 1
    (1.15742, 0.324, 1.544),
    (3.4287, 0.845, None),
    (-0.54216, 0.3, 1.544),
    (-0.63719, 0.05, None),  # 5
    (1.3683, 0.625, 1.544),
    (1.45676, 0.25, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.05, None),
    (0.0, 0.4, 1.517),  # 10
    (0.0, 0.407, None),  # 11
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
print(json.dumps(out))
