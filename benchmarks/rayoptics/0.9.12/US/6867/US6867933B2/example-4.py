"""Wide-angle lens for a digital camera that crops the picture, 5.31 mm, f/1.8, 100 degrees, example 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00107155, -1.34506e-05, 6.30511e-07, -5.27525e-09),
    2: (0.0, -0.00276477, -8.5862e-05, 1.06786e-05, -4.4956e-07),
    10: (0.0, -0.0156071, 0.00232751, -0.000251642, 1.34181e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.67, 5.811, 1.493),  # 1
    (4.378, 6.583, None),
    (17.799, 3.259, 1.81774),
    (-11.576, 0.305, None),
    (0.0, 0.1, None),  # 5
    (5.339, 2.627, 1.66132),
    (-6.489, 1.0, 1.81004),
    (7.866, 2.194, None),
    (4.092, 1.68, 1.493),
    (6.14, 0.64, None),  # 10
    (0.0, 0.3, 1.5168),
    (0.0, 0.5, None),  # 12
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
