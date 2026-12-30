"""Optical disc lens, 3 elements, 7.6048 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 632.8  # nm
STOP = 1  # not given in the patent
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (0.0, -4.936394e-05, -3.001336e-07, -1.000256e-09, -1.059663e-10, -2.80789e-13, -7.332009e-16, -6.233333e-19, 6.107049e-21, 4.320587e-22),
    5: (0.0, -0.0001104469, -3.780094e-06, -6.167017e-08, -1.300227e-09, -2.982336e-11, -7.112806e-13, -1.737936e-14, -4.316437e-16, -1.084928e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.37464, 1.89738, 1.4898),  # 1
    (-6.27888, 16.26108, None),
    (13.758418, 3.15214, 1.4898),
    (-29.54528, 0.63246, None),
    (5.972048, 6.55066, 1.4898),  # 5
    (17.36852, 3.67839, None),  # 6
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
