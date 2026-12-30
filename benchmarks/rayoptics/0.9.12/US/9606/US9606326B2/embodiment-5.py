"""Wide-angle lens, 6 elements, 3.829 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-6.708971, 0.0568782, -0.0272634, 0.0156637, -0.010794, 0.0, 0.0),
    3: (0.236639, -0.0087218, -0.0165776, 0.00945562, -0.012264, 0.0, 0.0),
    4: (-50.0, -0.0579389, -0.0105562, -0.00435616, -0.00904232, 0.0, 0.0),
    5: (-21.082087, -0.0423936, 0.0134494, -0.0128797, 0.00226051, 0.0, 0.0),
    6: (-50.0, -0.0473933, 0.00953978, 0.00418082, -0.00193654, 0.0, 0.0),
    7: (50.0, -0.0310471, -0.00427521, -0.00111608, -0.00132017, 0.0, 0.0),
    8: (-8.505141, -0.0365336, -0.000729941, -0.00204864, -0.00132217, 0.0, 0.0),
    9: (-3.098627, -0.0589622, 0.000852552, 0.00233099, -0.000525962, 0.0, 0.0),
    10: (-3.307933, -0.0367097, 0.0056689, -0.00027115, -0.000203627, -4.1855e-05, -6.1209e-05),
    11: (-2.9653, -0.0131097, 0.000871373, -0.000486806, -9.68878e-05, -1.1345e-05, 1.12028e-05),
    12: (-18.96969, -0.0207599, 0.0014551, -0.000543436, 2.94367e-05, 1.91096e-05, -2.29183e-06),
    13: (-4.723456, -0.0162875, 0.00212529, -0.000226702, 2.29245e-06, 1.26375e-06, -7.06526e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1775, None),  # 1
    (2.45163, 0.45637, 1.565),
    (7.59396, 0.605272, None),
    (9.20477, 0.23, 1.65),
    (4.10191, 0.081038, None),  # 5
    (8.26682, 0.719611, 1.565),
    (-25.5153, 0.284103, None),
    (-4.11016, 0.741233, 1.565),
    (-1.10031, 0.057491, None),
    (-0.85234, 0.399406, 1.65),  # 10
    (-1.10975, 0.05, None),
    (2.19753, 0.892119, 1.583),
    (1.01907, 0.7, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.566912, None),  # 15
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
