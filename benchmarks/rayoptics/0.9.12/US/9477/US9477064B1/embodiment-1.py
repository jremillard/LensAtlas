"""Miniature camera lens, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.4546, -0.014689, 0.0018974, -0.00010635, 3.3025e-06, 0.0, 0.0),
    2: (-1.0121, -0.00060816, -8.9044e-05, 4.1185e-05, 0.00038514, 0.0, 0.0),
    3: (13.69, -0.012196, 0.012422, -0.00015645, -0.0031952, 0.00094406, 0.0),
    4: (-19.04, 0.020861, 0.041589, -0.021677, -0.0088396, 0.0032519, 0.0),
    5: (90.0, 0.052776, -0.055889, 0.021256, -0.029422, 0.0, 0.0),
    6: (39.791, -0.17665, 0.094758, -0.061702, 0.012806, 0.0, 0.0),
    8: (-4.4477, -0.045326, 0.022416, -0.016128, 0.0052871, 0.0, 0.0),
    9: (-0.32573, 0.22606, -0.32396, 0.27331, -0.1128, 0.019077, 0.0),
    10: (-4.3284, 0.13537, -0.27364, 0.22612, -0.094986, 0.015551, 0.0),
    11: (-90.0, 0.083111, -0.010431, -0.0072902, 0.0025887, -0.00022014, 0.0),
    12: (-6.7515, -0.027893, 0.0089968, -0.0014395, 0.00013804, -6.6936e-06, -5.5074e-06),
    13: (-0.47054, -0.070179, 0.010707, -0.0013221, -4.054e-06, 1.9083e-05, -1.5949e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.963, 0.5, 1.544),  # 1
    (1.344, 1.552, None),
    (-6.496, 1.058, 1.544),
    (-2.654, 0.073, None),
    (-24.361, 0.633, 1.544),  # 5
    (-15.308, 0.05, None),
    (0.0, 0.46, None),
    (2.147, 1.428, 1.544),
    (-1.369, 0.11, None),
    (-0.936, 0.516, 1.639),  # 10
    (-4.153, 0.162, None),
    (1.692, 0.994, 1.544),
    (2.098, 0.7, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.673, None),  # 15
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
