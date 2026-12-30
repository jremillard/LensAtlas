"""Miniature camera lens, 6 elements, 5.175 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    3: (0.4367, 0.0, -0.00972736, 0.0, -0.000247005, 0.0, -0.00178252, 0.0, -0.00154902, 0.0, -0.000570639, 0.0, 0.00117619, 0.0, -0.000576891),
    4: (10.0, 0.0, -0.0521377, 0.0, 0.064373, 0.0, -0.0365371, 0.0, -0.00138663, 0.0, 0.00733245, 0.0, -0.00288204, 0.0, 0.000367563),
    5: (10.0, -0.0105893, -0.0685944, -0.0793513, 0.429529, -0.472744, 0.284781, -0.130904, 0.0345903, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-2.1351, 0.00376836, -0.100479, 0.0945402, 0.0498807, -0.0359329, -0.00434451, -0.0155378, 0.0162126, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -0.018929, -0.063386, 0.0241394, -0.0239148, 0.00520785, 0.00508842, -0.000805683, -0.000210997, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-12.9731, -0.0165268, -0.00480518, -0.0906291, 0.152376, -0.110413, -0.00151032, 0.0382472, -0.0128606, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 0.137012, -0.318743, 0.158802, 0.0728286, -0.0246552, -0.134941, 0.123157, -0.0317957, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (10.0, 0.210708, -0.230084, -0.0920345, 0.216573, -0.088761, -0.0250632, 0.0348919, -0.0085199, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.2461, 0.22124, 0.0852293, -0.221932, 0.0683025, 0.026768, -0.012809, -0.00348355, 0.000380194, 0.00126444, -0.000310116, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 0.0273051, 0.16535, -0.0597539, -0.0258441, 0.00686131, 0.0035011, 0.000429433, -0.000351258, -0.000209672, 6.20708e-05, 0.0, 0.0, 0.0, 0.0),
    13: (-12.0, 0.0, -0.0982408, 0.0, 0.0282182, 0.0, -0.00320026, 0.0, 0.000124649, 0.0, 1.19703e-06, 0.0, -8.77855e-08, 0.0, 0.0),
    14: (-3.5343, -0.112939, 0.0343391, -0.0102159, 0.00287257, 0.00165912, -0.000906855, -7.08944e-05, 2.27633e-05, 2.63955e-05, -5.48434e-06, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.33, None),  # 1
    (0.0, -0.33, None),
    (2.0152, 0.881, 1.535),
    (135.2864, 0.107, None),
    (209.8366, 0.32, 1.635),  # 5
    (4.1855, 0.402, None),
    (5.0029, 0.429, 1.535),
    (6.9754, 0.334, None),
    (-7.7121, 0.4, 1.635),
    (-6.4915, 0.346, None),  # 10
    (-5.2869, 0.618, 1.535),
    (-3.0491, 0.125, None),
    (1.9287, 0.768, 1.535),
    (1.047, 1.001, None),
    (0.0, 0.11, 1.517),  # 15
    (0.0, 0.21, None),  # 16
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[4]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
print(json.dumps(out))
