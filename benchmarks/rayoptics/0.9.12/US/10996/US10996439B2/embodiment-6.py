"""Wide-angle lens, 5 elements, f/1.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-8.3275, 0.0062659, -0.00059802, 4.2501e-05, -1.9293e-06, 5.4198e-08, -8.5643e-10, 5.9122e-12),
    2: (-13.6091, 0.0073792, -0.0010189, 0.00011126, -7.6866e-06, 3.1636e-07, -6.9773e-09, 6.2871e-11),
    3: (1.1901, 0.013749, -0.015143, 0.0064321, -0.0016159, 0.00022106, -1.509e-05, 3.467e-07),
    4: (0.2038, -0.061876, 0.076986, -0.11055, 0.11076, -0.065856, 0.02004, -0.0023824),
    5: (7.8001, -0.0075171, 0.0045988, -0.0052098, 0.0031366, -0.00096631, 0.00014611, -8.6597e-06),
    6: (5.8371, -0.052585, 0.019331, -0.0074046, 0.0015242, -0.00010935, -6.4066e-06, 9.2434e-07),
    7: (-8.1015, -0.010349, 0.0052755, -0.002127, 0.0004735, -5.6499e-05, 3.3914e-06, -8.0435e-08),
    8: (23.1813, -0.044764, 0.017924, -0.0047375, 0.00084271, -8.6118e-05, 4.5183e-06, -9.4324e-08),
    9: (-0.8392, -0.062792, 0.004652, -0.000889, 0.00055959, -0.00011964, 1.097e-05, -3.8216e-07),
    10: (-1.9615, -0.019007, -0.0075421, 0.0043545, -0.0010907, 0.00014769, -1.015e-05, 2.7401e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.1636, 1.5088, 1.53),  # 1
    (-2.7766, 0.2011, None),
    (3.9558, 0.9187, 1.62),
    (1.6632, 1.4407, None),
    (10.3352, 1.2191, 1.53),  # 5
    (-6.6093, 0.4154, None),
    (3.0231, 1.8903, 1.53),
    (-14.2687, 0.6928, None),
    (2.321, 1.2657, 1.62),
    (2.0614, 0.8545, None),  # 10
    (0.0, 0.21, 1.51),
    (0.0, 0.0921, None),  # 12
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
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
