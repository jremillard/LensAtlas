"""Wide-angle lens, 4 elements, 0.785 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.039  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, -0.109473, 0.0323296, 0.00359101, -0.000873955, -0.000387269, -2.05997e-05, 1.08376e-05, 6.17565e-06, 1.48539e-06, -5.80385e-07, -1.11525e-07, -3.11264e-08, -5.36088e-10, 6.19375e-09, 2.56661e-09, -5.68227e-11, -5.37297e-10, 8.84899e-11),
    4: (-1.0, 0.103196, -0.0746155, -0.073529, 0.0165616, 0.0146194, 0.00615196, 0.00193076, 0.000179251, -9.70726e-06, 0.000167504, -0.000117825, -0.000122839, -9.95548e-05, -5.95826e-05, -5.88284e-06, 1.59735e-05, 1.75314e-05, -5.70999e-06),
    5: (-1.0, 0.186366, -0.0354391, -0.0622519, -0.0065595, 0.0257143, 0.0157593, -0.0100002, -0.0105116, 0.00698253, 0.00350574, 3.39266e-05, -0.000976987, -0.000724161, -0.000172387, 7.76195e-05, 0.000122487, 5.74794e-05, -3.76576e-05),
    6: (-1.0, 0.029726, -0.0740899, -0.0121869, 0.101768, 0.0909993, -0.0752594, -0.238486, -0.136284, 0.340228, 0.362878, -0.426406, -0.158022, 0.371372, -0.172999, -0.115243, 0.0792883, 0.0745992, -0.044522),
    8: (-1.0, 0.532974, -2.04, -7.53414, 41.6763, -7.12646, -119.58, -152.34, 186.795, 1238.49, -123.741, -1447.97, -4264.34, -2444.21, 3972.31, 49044.3, -10267.7, -161194.0, 136354.0),
    9: (-1.0, 0.417383, -1.19777, 1.54683, -0.504747, -0.491451, -0.0281003, 0.209002, 0.182649, 0.0490114, -0.0386469, -0.0787345, -0.0712486, -0.0373169, -0.00319576, 0.0250949, 0.0525043, 0.0209098, -0.0307445),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.3871, 1.1, 1.7762),  # 1
    (4.2987, 2.0, None),
    (15.6586, 1.1, 1.5334),
    (1.1349, 0.4439, None),
    (1.7264, 2.3112, 1.61965),  # 5
    (46.7464, 0.2122, None),
    (0.0, 0.2529, None),
    (-3.2626, 1.6875, 1.5334),
    (-0.7205, 1.819247, None),  # 9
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
