"""Wide-angle lens for a digital camera that crops the picture, 5.31 mm, f/2, 100 degrees, example 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00103238, -2.30098e-06, 2.74998e-07, -2.21371e-09),
    2: (0.0, -0.0050017, 0.000171286, -6.47913e-06, 1.47945e-07),
    3: (0.0, 2.15515e-05, 4.95686e-05, -1.33385e-06, 2.68003e-08),
    9: (0.0, -0.013998, -0.000543951, -8.19861e-05, 7.0539e-07),
    10: (0.0, -0.00999308, 0.000297384, -4.42063e-05, 7.60229e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.795, 7.891, 1.493),  # 1
    (4.243, 5.201, None),
    (16.33, 1.228, 1.84666),
    (556.791, 3.692, None),
    (0.0, 0.1, None),  # 5
    (6.101, 1.645, 1.7545),
    (-4.464, 1.0, 1.7985),
    (-73.509, 1.155, None),
    (-7.367, 1.458, 1.493),
    (-4.051, 3.0, None),  # 10
    (0.0, 0.53, 1.5168),
    (0.0, 0.3, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.5, None),  # 14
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
