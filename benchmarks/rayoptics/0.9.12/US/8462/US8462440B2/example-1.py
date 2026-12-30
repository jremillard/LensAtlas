"""Wide-angle lens, 14 elements, 1 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.669359, -0.026, -0.0348578, 0.00637046, -0.0545424),
    25: (5.4847, -0.0189495, 0.00481412, -0.00922734, -0.101663),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.48, 0.14, 1.59282),  # 1
    (1.865, 0.58, None),
    (2.041, 0.14, 1.497),
    (1.436, 0.92, None),
    (2.369, 0.14, 1.43875),  # 5
    (0.752, 0.77, None),
    (4.71, 0.35, 1.92286),
    (1.54, 0.45, None),
    (3.352, 0.35, 1.91082),
    (-7.811, 0.28, None),  # 10
    (-84.07, 0.14, 1.801),
    (1.446, 0.33, 1.72047),
    (-2.619, 0.07, None),
    (-2.765, 0.35, 1.618),
    (0.749, 0.4, 1.65412),  # 15
    (-2.906, 0.51, None),
    (0.0, 0.04, None),
    (6.257, 0.17, 1.834),
    (1.5, 0.03, None),
    (1.25, 0.4, 1.497),  # 20
    (-0.682, 0.14, 1.834),
    (-52.074, 0.01, None),
    (5.967, 0.36, 1.497),
    (-0.921, 0.01, None),
    (-2.299, 0.19, 1.71736),  # 25
    (-1.883, 2.82, None),  # 26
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
