"""Miniature camera lens, 3 elements, 5.4 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.26753, -0.0046361, -0.00049761, 2.6586e-05, -0.00016109, 2.0081e-05),
    2: (-48.7757, -0.008773, 0.00032454, -0.0012938, 0.00032365, 0.0),
    4: (0.67772, 0.00025747, -0.0030729, -0.002491, 0.010149, 0.0),
    5: (-3.00181, -0.085716, 0.033917, -0.016257, 0.0042328, -0.00033895),
    6: (-0.01, -0.0033966, -0.0063825, 0.002082, -0.00028069, 9.1149e-06),
    7: (-10.0205, -0.025342, 0.0034206, -0.00051788, 4.8143e-05, -2.6877e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.085, 1.3, 1.58913),  # 1
    (-40.78, 0.4, None),
    (0.0, 1.16, None),
    (-1.807, 1.46, 1.5318),
    (-1.144, 0.1, None),  # 5
    (7.351, 0.85, 1.583),
    (1.858, 0.8, None),
    (0.0, 0.3, 1.51633),
    (0.0, 0.2, None),
    (0.0, 0.3, 1.51633),  # 10
    (0.0, 1.09689, None),  # 11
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
