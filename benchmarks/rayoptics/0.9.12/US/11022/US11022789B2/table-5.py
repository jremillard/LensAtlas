"""Camera lens, 7 elements, 2.245 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (-8.6873, -0.0034428, 5.1418e-06, -0.00077574, 0.00021516, -3.1262e-05),
    11: (5.4719, -0.0080609, 3.2449e-05, -0.00029764, 5.7982e-05, -5.3481e-06),
    14: (-7.6567, 0.0061786, -0.00088641, 0.00010347, -7.7893e-06, 2.2764e-07),
    15: (-7.0835, -0.0024097, 0.00053792, -1.4962e-05, -2.6757e-06, 1.0881e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.706, 1.0, 1.9537),  # 1
    (4.85, 2.727, None),
    (415.404, 0.5, 1.5688),
    (2.456, 2.832, None),
    (7.536, 1.218, 1.9537),  # 5
    (275.631, 0.5, None),
    (0.0, 0.7, None),
    (-15.181, 1.272, 1.883),
    (-4.955, 0.3, None),
    (7.85, 1.821, 1.5533),  # 10
    (-8.471, 0.413, None),
    (-7.415, 0.3, 2.0027),
    (7.008, 0.3, None),
    (4.093, 2.749, 1.5533),
    (-5.025, 1.668, None),  # 15
    (0.0, 0.7, 1.5168),
    (0.0, 1.0, None),  # 17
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
