"""Camera lens, 5 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    4: (1.21956, -0.004026, 0.0, 2.63085e-06, 1.37595e-07, 7.28474e-10, -8.86419e-11, -1.42475e-12, -3.03952e-14, -3.3665e-16),
    9: (-0.0303103, -0.00848312, 0.0, 2.21494e-06, 1.2547e-07, -5.97302e-09, -2.14538e-10, -4.67757e-12, -8.47523e-14, -1.38487e-15),
    10: (-1.31433, 0.00381387, 0.0, -6.17439e-06, -1.06032e-07, -2.77079e-09, -2.45322e-11, -8.06784e-12, 7.48805e-14, 1.04863e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (24.38, 8.12, 1.60311),  # 1
    (34.791, 3.33, None),
    (-64.815, 2.0, 1.84666),
    (49.204, 0.67, None),
    (52.157, 2.27, 1.492),  # 5
    (66.69, 0.33, None),
    (43.398, 6.96, 1.63636),
    (-45.921, 25.98, None),
    (-16.915, 2.67, 1.492),
    (-17.658, 43.2, None),  # 10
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
                coefs=[0.0, *terms],  # starts with r^1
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
