"""Miniature camera lens, 5 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0691, 0.012819, -0.012774, 0.0071902, -0.01907, 0.0),
    2: (-36.984, -0.0073735, -0.079849, 0.023367, 0.0026266, 0.0),
    3: (0.0, 0.074005, -0.073221, 0.019838, 0.025006, 0.0),
    4: (14.763, 0.024962, 0.011805, -0.017987, 0.01034, 0.0),
    5: (0.0, -0.069792, -0.0076877, 0.032156, -0.031754, 0.0),
    6: (0.0, -0.0068123, -0.082799, 0.058992, -0.020776, 0.0),
    7: (-101.54, -0.0011014, -0.017923, -0.067548, 0.056115, -0.018166),
    8: (-7.9624, 0.034197, -0.033333, 0.0079714, -0.00069532, 1.0098e-05),
    9: (-10.389, -0.090596, 0.022209, -0.0037819, 0.00050937, -4.6163e-05),
    10: (-6.3248, -0.049536, 0.011043, -0.001978, 0.00019725, -9.8808e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.763, 0.9, 1.534),  # 1
    (-5.672, 0.063, None),
    (-9.198, 0.364, 1.614),
    (4.163, 0.308, None),
    (14.875, 0.551, 1.534),  # 5
    (11.495, 0.305, None),
    (-4.748, 0.9, 1.614),
    (-5.587, 0.058, None),
    (2.809, 0.9, 1.534),
    (1.784, 0.3, None),  # 10
    (0.0, 0.3, 1.517),
    (0.0, 0.7, None),  # 12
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
