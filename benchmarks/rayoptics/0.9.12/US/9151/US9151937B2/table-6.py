"""Miniature camera lens, 8 elements, 1.52 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.076  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-7.734, 0.118541, -0.0585984, 0.0276156, -0.00767536, 0.00118366, -7.33016e-05, 0.0),
    2: (0.0, 0.0848095, -0.0172116, -0.0125962, 0.00637573, -0.000849967, -3.53042e-06, 0.0),
    3: (-3.546, 0.270583, -0.25449, 0.189589, -0.187543, 0.0594237, 0.0, 0.0),
    4: (-1.947, 0.0960228, -0.0278077, -0.00247936, -0.0589337, 0.160644, 0.0, 0.0),
    5: (-24.611, -0.129167, 0.192617, -0.0667246, -0.0941339, -0.07649, 0.0, 0.0),
    6: (0.0, 0.0710538, 0.304047, -0.745538, -0.167999, 0.547114, 0.0, 0.0),
    7: (-4.762, 0.0968323, 0.365189, -0.802417, 0.0747746, 0.635189, 0.0, 0.0),
    8: (-0.571, 0.0495207, -0.112153, 0.703902, -1.28927, 1.11371, 0.0, 0.0),
    10: (0.062, 0.0137414, -0.0571487, -0.0366765, 0.418364, -0.483502, 0.0, 0.0),
    11: (0.0, 0.142573, -0.653135, 0.384898, 2.63676, -3.6158, 0.420017, 0.440252),
    12: (-495.266, 0.185957, -0.801875, 0.778375, 2.01491, -2.75814, 0.0, 0.0),
    13: (-4.665, 0.182826, -0.329495, 0.573943, -0.156281, -0.14567, 0.0, 0.0),
    14: (-1.122, -0.059088, 0.180998, -0.420905, 0.348644, -0.135538, 0.0, 0.0),
    15: (-4.154, -0.253695, 0.345811, -0.337286, 0.158499, -0.0270778, 0.0, 0.0),
    16: (-420.2, -0.0470698, -0.0174511, 0.0168346, -0.00441443, 0.000527904, -2.63829e-05, 0.0),
    17: (-9.247, -0.0776409, 0.025424, -0.00861348, 0.00179672, -0.000229048, 1.31057e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-0.784, 0.48, 1.53071),  # 1
    (-130.797, 0.05, None),
    (0.642, 0.59, 1.53071),
    (2.354, 0.49, None),
    (-2.684, 0.29, 1.6349),  # 5
    (17.387, 0.04, None),
    (2.98, 0.7, 1.53071),
    (-1.789, -0.11, None),
    (0.0, 0.21, None),
    (1.41, 0.54, 1.53463),  # 10
    (-25.302, 0.05, None),
    (-63.214, 0.3, 1.6349),
    (2.768, 0.71, None),
    (-2.355, 0.65, 1.53463),
    (-0.912, 0.13, None),  # 15
    (-251.493, 0.59, 1.53463),
    (1.312, 1.46, None),  # 17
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
