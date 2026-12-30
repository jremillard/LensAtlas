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
    5: (-0.13082, 0.00339173, 0.0, -2.73359e-06, 6.23249e-09, -2.92059e-10, -3.70598e-13, 2.9472e-14, 6.71573e-16, 1.07603e-17),
    9: (-0.145031, 0.000152471, 0.0, 1.275e-06, -3.38225e-08, -5.54289e-10, -7.8147e-12, -8.70558e-14, 0.0, -6.64214e-18),
    10: (-0.214717, 0.00342646, 0.0, 1.74579e-06, 0.0, 1.44675e-10, 0.0, -8.01771e-13, 0.0, -4.26004e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (24.659, 8.33, 1.6968),  # 1
    (42.578, 3.23, None),
    (-67.819, 1.67, 1.84666),
    (52.381, 0.81, None),
    (76.727, 2.67, 1.492),  # 5
    (-575.91, 0.33, None),
    (111.667, 6.17, 1.72825),
    (-55.35, 21.79, None),
    (-14.943, 2.67, 1.492),
    (-20.16, 46.62, None),  # 10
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
