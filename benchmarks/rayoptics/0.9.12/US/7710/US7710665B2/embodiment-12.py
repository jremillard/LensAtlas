"""Miniature camera lens, 5 elements, 5.703 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.503257, -0.00057715464, -0.0015043447, 2.17141615e-05, -0.0003521768, 0.0, 0.0),
    2: (-2.1566473, 0.0010652303, -0.0010862864, -0.00033753821, -0.0001945383, 0.0, 0.0),
    7: (-6.427966, -0.0027020876, -0.0043560208, 0.00241747197, 7.9775377e-05, -6.0289779e-05, 0.0),
    8: (-4.620452, -0.064969274, 0.024603015, -0.0054739765, 0.00066075937, 3.34774169e-05, 0.0),
    9: (-274.99038, -0.038480857, 0.0018837664, 0.0045889099, -0.0018543626, 0.000293054803, -1.633359e-05),
    10: (-8.229646, -0.028248956, 0.005382257, -0.0007357206, 4.7602796e-05, -1.2907503e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.588, 1.16, 1.583),  # 1
    (-9.332, 0.06, None),
    (-59.298, 0.74, 1.697),
    (-3.022, 0.05, None),
    (-3.023, 0.52, 1.626),  # 5
    (4.141, 0.55, None),
    (-8.142, 1.5, 1.53),
    (-1.3, 0.1, None),
    (-6.713, 1.04, 1.53),
    (1.943, 1.0, None),  # 10
    (0.0, 0.145, 1.517),
    (0.0, 0.74, None),  # 12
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
