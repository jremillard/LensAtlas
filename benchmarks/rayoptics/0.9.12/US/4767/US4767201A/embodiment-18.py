"""Camera lens, 4 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    4: (0.725553, -0.00189353, 0.0, 1.63112e-06, 1.2873e-07, -1.17176e-09, -8.02144e-11, -1.69432e-12, -2.66045e-14, -3.6944e-16),
    7: (-0.0303103, -0.00834305, 0.0, 2.10702e-06, 1.17386e-07, -5.4959e-09, -1.94141e-10, -4.16296e-12, -7.41826e-14, -1.19214e-15),
    8: (-1.31433, 0.00375089, 0.0, -5.87355e-06, -9.92e-08, -2.54945e-09, -2.21999e-11, -7.18024e-12, 6.5542e-14, 9.02696e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (26.113, 8.31, 1.60311),  # 1
    (52.142, 3.39, None),
    (-84.056, 2.03, 1.84666),
    (53.858, 3.05, None),
    (46.093, 7.46, 1.63636),  # 5
    (-54.212, 27.38, None),
    (-17.199, 2.71, 1.492),
    (-18.298, 39.82, None),  # 8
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
