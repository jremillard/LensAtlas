"""Camera lens, 10 elements, 28.35 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d19
    1: (2.325, 1.824, 36.979415),
    2: (0.543, 0.547, 42.185613),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 4.5953e-06, 9.9991e-09, -2.0837e-11, 1.7491e-13),
    17: (0.0, 2.9966e-05, 4.0779e-08, -5.8636e-11, -3.0654e-13),
}  # fmt: skip


def rows(d4, d11, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (53.7486, 2.0612, 1.816),  # 1
        (21.6395, 8.881, None),
        (93.1872, 3.7731, 1.80518),
        (-245.6779, d4, None),
        (80.3218, 1.6552, 1.60311),  # 5
        (25.5832, 6.5382, None),
        (-75.5025, 1.6914, 1.59551),
        (56.713, 0.15, None),
        (31.5499, 7.175, 1.83481),
        (-32.1637, 1.6819, 1.7552),  # 10
        (-94.4425, d11, None),
        (25.9405, 2.9364, 1.7725),
        (46.4368, 6.9646, None),
        (0.0, 5.3095, None),
        (-18.8378, 1.7419, 1.7552),  # 15
        (53.8952, 3.9452, 1.6779),
        (-46.0711, 1.7874, None),
        (-914.6193, 5.7503, 1.7725),
        (-22.5627, d19, None),  # 19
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
