"""Wide-angle lens, 7 elements, 1.339 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.068  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (185.6974, 0.000128, -0.00023702, 2.0051e-05, -6.8875e-07, 1.5995e-08),
    4: (-0.8793, 0.014252, 0.00055575, 0.00016295, -0.00021354, 1.5885e-05),
    7: (0.0, -0.0053725, 0.0011076, 0.0012287, -0.0052168, 0.0054533),
    8: (0.0, 0.0086229, 0.00085836, -0.0056865, 0.0042209, -0.010456),
    10: (10.1875, 0.012213, 0.01426, 0.0018007, -0.038744, 0.014469),
    11: (-0.6267, -0.08672, -0.014084, -0.032375, 0.021821, -0.0059221),
    12: (-1.908, -0.0083845, 0.00041484, 0.000633, 4.4256e-05, -2.4613e-05),
    13: (-11.746, 0.0013124, 0.0020433, 8.7725e-05, -1.2542e-05, -4.7043e-07),
    14: (0.6506, 0.0085545, 0.001107, 0.00060702, -0.00012408, 5.0147e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.5, 0.95, 1.77),  # 1
    (3.9, 2.3, None),
    (72.8, 0.9, 1.51),
    (1.5, 1.88, None),
    (13.5, 1.89, 1.92),  # 5
    (-7.7, 0.3, None),
    (82.0, 0.6, 1.51),
    (-132.5, 0.05, None),
    (0.0, 0.1, None),
    (6.0, 2.2, 1.54),  # 10
    (-1.4, 0.55, 1.64),
    (-15.9, 0.24, None),
    (4.8, 1.8, 1.59),
    (-3.9, 1.05, None),
    (0.0, 0.55, 1.52),  # 15
    (0.0, 0.5, None),
    (0.0, 0.4, 1.52),
    (0.0, 0.46956, None),  # 18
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
