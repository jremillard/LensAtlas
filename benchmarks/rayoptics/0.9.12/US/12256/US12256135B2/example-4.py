"""Camera lens, 7 elements, 12.94 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.65  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, -0.00803294, 0.000642603, -1.71864e-05, -2.1821e-05, 5.95829e-06, -3.26994e-07),
    8: (0.0, -0.00937478, 0.000554245, -6.6946e-05, -6.99311e-06, 1.91513e-06, -4.3153e-08),
    11: (0.0, 0.00204929, 0.000243258, -7.52984e-05, 7.10962e-06, -4.53349e-07, 1.70146e-08),
    12: (0.0, 0.00256257, 0.000207946, -4.35551e-05, 3.28693e-06, -1.10371e-07, 1.45867e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.508, 1.1, 1.6968),  # 1
    (10.717, 1.0, None),
    (0.0, 1.02, None),
    (-13.463, 0.4, 1.69895),
    (4.776, 1.39, 1.83481),  # 5
    (-9.237, 0.16, None),
    (-16.299, 0.43, 1.5311),
    (-187.887, 1.34, None),
    (-2.854, 0.86, 1.92286),
    (-4.834, 0.42, None),  # 10
    (-4.029, 0.55, 1.5311),
    (-5.433, 0.15, None),
    (132.002, 2.5, 2.001),
    (-13.257, 4.1799, None),  # 14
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
