"""Magnifier with relay for a head-worn display, 12.6997 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 1
EPD = 0.63  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 8.5154e-06, -3.21e-07, 4.009e-10, 5.416e-12, -2.4404e-14, 3.2668e-17),
    6: (3.0, -1.2464e-06, 1.5319e-09, 4.6979e-13, -1.064e-15, 4.5548e-19, 1.8313e-23),
    8: (3.0, -1.2464e-06, 1.5319e-09, 4.6979e-13, -1.064e-15, 4.5548e-19, 1.8313e-23),
    10: (0.0, 2.0238e-06, 2.2361e-08, -1.0468e-10, 4.7241e-13, 2.0573e-17, 1.333e-19),
    14: (0.0, 2.0238e-06, 2.2361e-08, -1.0468e-10, 4.7241e-13, 2.0573e-17, 1.333e-19),
    19: (4.9135, 0.00062842, -2.2704e-06, -1.3346e-08, 7.3415e-11, 1.2138e-12, -7.1008e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 19.2, None),  # 1
    (-58.636, 10.0, 1.49354),
    (-20.9887, 24.0, None),
    (0.0, 32.0, None),
    (675.5401, 11.0, 1.49354),  # 5
    (-82.5756, 0.192, None),
    (675.5401, 11.0, 1.49354),
    (-82.5756, 103.5256, None),
    (0.0, 20.0, None),
    (44.6622, 8.0, 1.49354),  # 10
    (-31.0249, 0.95, None),
    (-24.3594, 2.0, 1.59495),
    (-54.8983, 0.2, None),
    (44.6622, 8.0, 1.49354),
    (-31.0249, 0.95, None),  # 15
    (-24.3594, 2.0, 1.59495),
    (-54.8983, 20.08791, None),
    (16.0, 7.0, 1.49354),
    (-31.188, 8.07489, None),  # 19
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
