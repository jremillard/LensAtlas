"""Wide-angle lens, 6 elements, 3.186 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-50.0, 0.0512425, -0.13171, 0.121347, -0.117023, 0.0, 0.0),
    3: (-50.0, -0.0680206, -0.0659791, 0.014048, -0.0536309, 0.0, 0.0),
    4: (-3.997909, 0.068079, -0.215253, 0.128203, -0.0917108, 0.0, 0.0),
    5: (50.0, 0.0310064, -0.0235005, -0.015163, 0.00639847, 0.0, 0.0),
    6: (-24.798388, -0.00951439, 0.00587503, -0.0162406, 0.00446225, 0.0, 0.0),
    7: (35.686052, -0.0260881, -0.00121737, -0.00393618, 0.00114287, 0.0, 0.0),
    8: (0.005386, 0.0308719, 0.0092878, 0.00233988, -0.0016352, 0.0, 0.0),
    9: (-23.84944, -0.0399472, 0.00429032, 0.00467982, -0.00185631, 0.0, 0.0),
    10: (-0.750204, 0.00155747, 0.00352125, -0.00529972, 0.000434951, 0.000283954, -8.68977e-05),
    11: (-3.592243, 0.0266101, -0.00274139, -0.00249497, -0.000184987, 0.000177414, -1.09338e-05),
    12: (-21.007768, -0.0273471, -0.00337401, -0.0208039, 0.00881295, -0.00113895, 2.07978e-05),
    13: (-3.754841, -0.0274178, -0.00771512, 0.00381158, -0.000685832, 5.81595e-05, -1.92363e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.01936, None),  # 1
    (4.1405, 0.476616, 1.565),
    (-37.0774, 0.368259, None),
    (-3.52623, 0.23, 1.65),
    (-12.2793, 0.05, None),  # 5
    (2.83353, 0.689361, 1.565),
    (-11.0224, 0.127298, None),
    (-2.62991, 0.23, 1.55),
    (22.14586, 0.253844, None),
    (6.07414, 1.039422, 1.565),  # 10
    (-0.98434, 0.117452, None),
    (1.54088, 0.386301, 1.607),
    (0.57376, 0.8, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.376227, None),  # 15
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
