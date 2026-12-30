"""Miniature camera lens, 5 elements, 3.85 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.2603, 0.01243, -0.00028152, -0.00066131, -0.00025249, -9.1243e-05, -2.1999e-05, -9.572e-06, -1.6729e-06, -2.5344e-06),
    2: (39.2373, -0.077377, 0.0048917, -0.0044153, 0.00023163, -0.00026043, -1.9245e-05, -2.2082e-05, -1.1063e-05, -3.6232e-06),
    3: (-18.5651, -0.034191, 0.014536, -0.0032798, 0.00067902, -0.00013829, -3.9528e-06, -7.8283e-06, -5.5518e-06, 1.3059e-07),
    4: (2.0986, -0.020354, 0.010794, 0.00016618, 0.00050235, 5.6546e-05, -3.5131e-06, -3.8416e-06, -8.8233e-06, -8.2152e-08),
    5: (49.5583, -0.1152, 0.0050547, 0.0039277, 0.0016421, 0.00014013, -0.00012574, -0.00014277, -4.3896e-05, -2.0329e-05),
    6: (-43.3688, -0.14404, 0.0016624, 0.0067356, 0.0036824, 0.0012742, 0.00052323, 0.0001367, 4.3309e-05, 5.7417e-06),
    7: (99.0, -0.2279, -0.051047, -0.0080689, 0.0021049, 0.0015759, 0.00097538, 0.00038689, 0.00012597, 2.9108e-05),
    8: (11.2196, -0.25074, -0.0078997, 0.0032674, 0.010388, -0.0027305, -0.00022189, -0.00053993, -0.00010674, -7.7688e-05),
    9: (-19.2122, -1.15, 0.40009, -0.08767, 0.033195, -0.017341, 0.0048039, -0.0003938, 0.00018994, -0.00014143),
    10: (-5.8342, -1.4476, 0.092182, -0.047937, 0.048132, 0.00070324, 0.0075132, 0.00050404, 0.00065697, -0.00044028),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5351, 0.7029, 1.55),  # 1
    (6.7962, 0.0586, None),
    (3.9312, 0.2646, 1.67),
    (2.331, 0.3713, None),
    (7.6054, 0.3868, 1.55),  # 5
    (19.824, 0.37, None),
    (-32.2782, 0.5694, 1.67),
    (-7.1095, 0.485, None),
    (2.4773, 0.5798, 1.54),
    (1.1857, 0.3153, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.2365, None),  # 12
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
