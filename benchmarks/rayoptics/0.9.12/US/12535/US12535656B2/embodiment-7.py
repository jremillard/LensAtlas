"""Infrared projection lens of three plastic lenses, f/1.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
STOP = 1
EPD = 0.048  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (104.28, 2.8405, -82.218, 534.31, 11837.0, -294960.0, 2855800.0, -14486000.0, 37736000.0),
    3: (0.40339, -1.0632, 56.09, -1117.1, 11144.0, -64635.0, 227160.0, -478130.0, 557650.0),
    4: (-0.94205, 0.4307, -16.601, 332.58, -2834.9, 13639.0, -39450.0, 67014.0, -60578.0),
    5: (-1.0318, -0.092765, -5.055, 77.527, -442.71, 1367.4, -2513.1, 2739.4, -1641.8),
    6: (-6.3598, -0.22142, 2.5959, -8.5412, 14.973, -15.86, 10.169, -4.0873, 0.97767),
    7: (-74.672, -1.2979, 6.6216, -20.474, 44.941, -69.219, 70.343, -44.432, 15.736),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.07, None),  # 1
    (-9.015, 0.425, 1.6186),
    (-0.797, 0.294, None),
    (-0.304, 0.329, 1.6186),
    (-0.474, 0.033, None),  # 5
    (1.31, 0.761, 1.6186),
    (-1.866, 0.54, None),  # 7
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
out["image"] = focus(lens)
print(json.dumps(out))
