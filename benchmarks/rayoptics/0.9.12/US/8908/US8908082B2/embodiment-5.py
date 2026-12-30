"""Miniature camera lens, 4 elements, 2.88 mm, f/2.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    2: (-9.0528721, -0.012338742, 0.56782239, -0.37502224, -0.30280973, -0.24267178, 1.4865684, -0.24475783, -2.4827063, 1.7567785, 0.29943398, 0.0, -1.3705198, 0.0, 0.55355197),
    3: (3.0896744, -0.013940438, -0.089543092, -0.051821135, -0.020118481, 0.080806485, -0.9341842, 0.53746593, 0.87114331, -0.38305111, -2.1131147, 0.0, 1.833577, 0.0, -0.51534819),
    4: (-16.688827, -0.034526961, -0.27293518, -1.0419639, 1.9132663, 0.24194059, -3.6950646, -0.19226422, 5.4400248, -0.11123322, -5.6755133, 0.0, 3.8815535, 0.0, -1.5524709),
    5: (-22.82529, 0.090367483, -0.73946263, -0.004963064, 0.98598525, -0.09251005, -1.4264833, -0.033298737, 1.9520502, 0.069864313, -1.406979, 0.0, 0.71242487, 0.0, -0.19401883),
    6: (1.3392028, 0.12128543, -0.28415632, 0.063320003, 0.068794504, -0.0079511834, -0.17142495, 0.22707946, -0.10717888, 0.0066981361, 0.0030803801, 0.0, 0.0057650225, 0.0, -0.0033255713),
    7: (-4.8930828, 0.028872076, 0.26195944, -0.26862966, 0.062040482, 0.097579962, -0.055737719, -0.040056274, 0.019386598, 0.0054281796, 0.0030528557, 0.0, -0.0024707841, 0.0, 0.00027925553),
    8: (-12.057265, -0.1352248, -0.15733941, -0.011535276, 0.17698565, -0.010526541, -0.063806001, 0.00024278464, 0.018343054, 0.00043602051, -0.0030930701, -4.510265e-05, 0.00012891564, 0.0, 1.6832092e-05),
    9: (-5.8821333, -0.092354847, -0.028494986, -0.023370426, 0.070818547, -0.0085988154, -0.020176358, 0.00053921939, 0.0017419912, 0.00020047037, 0.00069953237, 2.9454562e-06, -0.00024623017, 0.0, 2.3283048e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.108, None),  # 1
    (1.322, 0.635, 1.533892),
    (7.488, 0.4, None),
    (-4.956, 0.35, 1.633463),
    (9.419, 0.21, None),  # 5
    (4.02, 0.568, 1.533892),
    (-1.493, 0.324, None),
    (14.559, 0.38, 1.533892),
    (0.886, 0.35, None),
    (0.0, 0.3, 1.51872),  # 10
    (0.0, 0.08, None),  # 11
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
