"""Miniature camera lens, 4 elements, 5 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-20.0, -0.0287906, -0.010042, 0.00612642, -0.00385125, 0.0),
    3: (0.763658, 0.00365208, 0.00530203, -0.00039855, -0.000429778, 0.0),
    4: (-1.32336, -0.0273738, 0.0134013, -0.0021029, -1.0318e-05, 0.0),
    5: (-2.73406, -0.00917435, 0.00720463, 0.000225528, -0.00038211, 0.0),
    6: (13.4801, 0.0182975, -0.00373206, 0.00250792, -0.000248875, 0.0),
    7: (-3.22893, -0.0246558, 0.00492926, -0.000404466, 2.4646e-05, 1.0504e-05),
    8: (3.26782, -0.0493107, 0.00812659, -0.000939729, 5.452e-05, -1.201e-06),
    9: (-4.73984, -0.0265931, 0.00460075, -0.00057451, 3.7136e-05, -9.96e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (38.1, 1.09, 1.497),
    (-2.325, 0.2, None),
    (3.045, 0.52, 1.84666),
    (1.931, 0.83, None),  # 5
    (-7.991, 1.94, 1.492),
    (-1.477, 0.29, None),
    (6.908, 0.9, 1.571),
    (1.433, 1.0, None),
    (0.0, 0.1, 1.5163),  # 10
    (0.0, 0.5, None),  # 11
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
