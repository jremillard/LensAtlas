"""Miniature camera lens, 6 elements, 4.561 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.28714, 0.0045991, 0.0039051, -0.023236, 0.0017067, 0.0019935, 0.016097, -0.018707),
    2: (145.22, -0.11511, 0.11704, -0.038109, -0.048003, 0.0034577, 0.012618, -0.0036018),
    3: (46.787, -0.14709, 0.19621, -0.062838, -0.043936, -0.0043364, 0.015972, 0.0039755),
    4: (4.1998, -0.063472, 0.095875, -0.030619, 0.0036001, -0.039498, 0.044032, -0.012439),
    5: (0.0, -0.11126, -0.022827, -0.013706, -0.018489, 0.048639, 5.5256e-06, -0.0049677),
    6: (-21.402, -0.09087, -0.039278, 0.010535, 0.018038, -0.010435, 0.0061081, 0.0021784),
    7: (-67.725, -0.10824, 0.076355, -0.01268, -0.0014308, 0.0014356, -0.0015183, 0.0003588),
    8: (-60.549, -0.11357, 0.060884, -0.0020836, -0.0023399, -0.00033045, 0.00012499, 4.9739e-06),
    9: (-4.8855, -0.068939, 0.0038455, 0.00017391, -0.00094978, 0.00060137, -0.0001878, 2.2561e-05),
    10: (0.0, 0.025901, -0.030101, 0.00907, -0.0015516, 0.00017367, -1.5383e-05, 6.5976e-07),
    11: (-1.8601, 0.022064, -0.015736, 0.0058107, -0.00099106, 8.9585e-05, -4.233e-06, 8.4472e-08),
    12: (-13.133, 0.0064569, -0.0081168, 0.0026529, -0.0005135, 5.2484e-05, -2.6751e-06, 5.9188e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.749, 0.592, 1.5439),  # 1
    (16.775, 0.062, None),
    (8.748, 0.293, 1.6448),
    (3.16, 0.508, None),
    (-86.862, 0.25, 1.713),  # 5
    (-8.901, 0.332, None),
    (-4.792, 0.407, 1.6355),
    (-11.211, 0.365, None),
    (3.077, 0.702, 1.5352),
    (-11.012, 0.637, None),  # 10
    (-1.315, 0.25, 1.5352),
    (-9.298, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.24, None),  # 14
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
