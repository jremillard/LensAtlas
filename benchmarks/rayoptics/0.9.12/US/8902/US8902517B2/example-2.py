"""Miniature camera lens, 5 elements, 2.762 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-2.000009, 0.0, 0.04177059, 0.0, -0.009488354, 0.0, 0.0008477861, 0.0, -0.0002748657, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.98827832, 0.0, 0.02759216, 0.0, 0.006672322, 0.0, -0.007698782, 0.0, 0.001080817, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.4113789, -0.004537925, -0.0293708, -0.06051048, 0.02582238, 0.02501082, -0.02644591, -0.01228386, 0.0006200243, -0.007309757, -0.007213348, 0.007713196, 0.01074336, 0.003516242, -0.01283934),
    4: (-1.000009, 0.003631456, -0.102334, 0.03380568, 0.03227923, -0.03847425, -0.03573858, -0.004126798, 0.03220717, 0.05482739, 0.06110615, -0.2205555, -0.1055548, 0.206321, 0.0),
    6: (-0.8290582, 0.0, -0.1001138, 0.0, 0.06048835, 0.0, 0.5590983, 0.0, -0.499521, 0.0, -6.467453, 0.0, 16.3036, 0.0, -4.570668),
    7: (-0.399991, 0.0, -0.3986451, 0.0, 0.3966991, 0.0, -0.05107997, 0.0, 0.09138137, 0.0, -0.3102352, 0.0, -0.8231243, 0.0, 1.397278),
    8: (-0.9088922, 0.0, -0.2551993, 0.0, 0.2243743, 0.0, -0.1691177, 0.0, -0.006964365, 0.0, 0.05679982, 0.0, 0.008144725, 0.0, -0.0277685),
    9: (-0.8944679, 0.0, 0.03542859, 0.0, -0.0591547, 0.0, 0.006125592, 0.0, 0.006844387, 0.0, -0.001294273, 0.0, -0.002185979, 0.0, 0.0007288721),
    10: (-3.979739, 0.0, -0.1198902, 0.0, 0.005971662, 0.0, 0.01040314, 0.0, -0.00177651, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-2.861075, 0.0, -0.1256366, 0.0, 0.03843862, 0.0, -0.009661319, 0.0, 0.001033402, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.5727, 0.38, 1.5302),  # 1
    (-3.2958, 0.2, None),
    (1.705, 0.782, 1.4714),
    (-13.2621, 0.25, None),
    (0.0, 0.265, None),  # 5
    (-2.2679, 0.34, 1.6317),
    (-7.1703, 0.116, None),
    (1.3717, 0.382, 1.5311),
    (2.5419, 0.428, None),
    (1.1573, 0.495, 1.5311),  # 10
    (1.0829, 0.5, None),
    (0.0, 0.15, 1.5168),
    (0.0, 0.338, None),  # 13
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
