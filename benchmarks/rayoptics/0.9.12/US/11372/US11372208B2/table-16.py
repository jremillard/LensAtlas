"""Miniature camera lens, 5 elements, 5.48 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-9.7869, 0.39105, -0.68508, 1.5736, -3.0977, 4.6725, -4.927431937, 3.3763, -1.341, 0.23444),
    2: (99.0, -0.0040284, 0.059779, -0.26972, 0.96042, -2.2396, 3.33486289, -3.0553, 1.5723, -0.34812),
    3: (0.7125, 0.010186, 0.10152, -0.033517, -0.42581, 1.2888, -1.886534514, 1.5203, -0.62199, 0.089603),
    4: (-82.9669, 0.069879, 0.10726, -0.30311, 1.162, -2.8741, 4.677031086, -4.5773, 2.4657, -0.5515),
    5: (99.0, -0.12953, 0.10669, -0.14059, 0.57399, -1.2193, 1.827854006, -1.8044, 1.0175, -0.25035),
    6: (-99.0, -0.076873, 0.11889, -0.2169, 0.63079, -0.99941, 1.079442954, -0.78656, 0.3557, -0.078761),
    7: (-4.5386, -0.10012, -0.04801, 0.062744, -0.061166, 0.049087, -0.027798623, 0.0097394, -0.0018271, 0.00013894),
    8: (-3.0995, -0.061333, -0.035985, 0.046006, -0.027365, 0.010159, -0.002570854, 0.00042801, -4.0305e-05, 1.523e-06),
    9: (-2.5613, -0.07311, 0.052005, -0.028514, 0.012435, -0.0041028, 0.000912179, -0.00012445, 9.3579e-06, -2.9779e-07),
    10: (-88.8291, -0.046777, 0.0031767, 0.0051824, -0.0039358, 0.0016109, -0.000387498, 5.3577e-05, -3.9188e-06, 1.1707e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4683, 0.6348, 1.55),  # 1
    (21.1825, 0.2354, None),
    (-5.4451, 0.23, 1.64),
    (5.1596, 0.3624, None),
    (14.2688, 0.2437, 1.67),  # 5
    (-50.0483, 1.1862, None),
    (2.6197, 0.3041, 1.55),
    (1.7671, 0.5157, None),
    (10.343, 0.6125, 1.64),
    (5.552, 0.0952, None),  # 10
    (0.0, 0.3, 1.52),
    (0.0, 0.59, None),  # 12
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
