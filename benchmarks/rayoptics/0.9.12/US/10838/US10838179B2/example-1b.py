"""Projection lens with an intermediate image, 7.46 mm, f/2.5, 135 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 0.37  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-2.2303863707, 0.0005934865177, -5.5214830356e-06, -4.7810130831e-07, 1.7266351409e-08, -2.1944092816e-11, -8.9217997578e-12, 1.1835040062e-13, 1.9812484654e-15, -5.0437871041e-17, -7.2259851204e-20, 8.9232672372e-21, -3.7905184864e-23, -5.948105918e-25, 4.344076484e-27),
    2: (-16.000001669, 0.00089304848786, -0.00010631852523, 1.6534353217e-05, -1.9436051391e-06, 1.5601936768e-07, -8.8082963749e-09, 3.60018113e-10, -1.0802949795e-11, 2.3804482681e-13, -3.8040779225e-15, 4.2866646933e-17, -3.2283777031e-19, 1.458367628e-21, -2.9891167401e-24),
    9: (0.0, 0.0, -4.8932689363e-05, 0.0, 1.1659600714e-08, 0.0, 2.4584736304e-10, 0.0, -3.2048099681e-13, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 0.0, -4.2703972942e-05, 0.0, 7.6369345203e-09, 0.0, 3.390994365e-10, 0.0, -7.6316904201e-13, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    17: (-16.000006838, -0.00026044996332, 8.4021209852e-05, -1.0673878463e-05, 3.8911814665e-07, 4.3612584932e-08, -5.68521824e-09, 1.5814794803e-10, 1.4949203793e-11, -1.2466380258e-12, 4.8429489777e-15, 2.4463805447e-15, -5.8765544839e-17, -1.5683277766e-18, 5.4529421685e-20),
    18: (-4.0092100119, -0.00030355906384, 9.449900779e-05, -1.0477322645e-05, 4.5619610724e-07, 2.8491540227e-08, -5.032033308e-09, 2.3054675416e-10, 7.7515084926e-12, -1.1637237572e-12, 1.94818357e-14, 1.8097312178e-15, -6.3286247217e-17, -6.6718610062e-19, 3.6577415411e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-44.3204, 5.0, 1.53158),  # 1
    (-1417.051, 15.41, None),
    (82.4188, 3.275, 1.58913),
    (30.7666, 5.3165, None),
    (45.6383, 2.1543, 1.8919),  # 5
    (24.2352, 6.8248, None),
    (64.4999, 1.7533, 1.71299),
    (18.3631, 8.9822, None),
    (30.4215, 3.7176, 1.58573),
    (28.3248, 21.8359, None),  # 10
    (49.0386, 13.9993, 1.804),
    (-32.0595, 2.0, 1.80518),
    (-80.4358, 17.4526, None),
    (48.289, 13.4356, 1.497),
    (-23.3246, 1.6557, 1.84666),  # 15
    (-54.0229, 21.3983, None),
    (-40.1407, 4.4589, 1.6935),
    (-22.955, 65.3564, None),
    (-156.0746, 13.2953, 1.7725),
    (-62.688, 122.5587, None),  # 20
    (163.0959, 7.4701, 1.85026),
    (-352.6655, 69.9998, None),
    (25.9154, 10.2271, 1.497),
    (-215.5107, 4.0091, 1.51742),
    (19.8552, 4.6902, None),  # 25
    (0.0, 9.7247, None),
    (-26.8569, 1.2006, 1.85478),
    (96.6154, 0.2449, None),
    (142.0026, 4.2556, 1.497),
    (-34.4511, 0.1996, None),  # 30
    (92.4923, 5.0758, 1.497),
    (-35.2584, 42.2219, None),
    (92.7669, 7.9994, 1.89286),
    (-223.02, 31.0168, None),
    (0.0, 29.0, 1.51633),  # 35
    (0.0, -0.0363, None),  # 36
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
out["Bf"] = None  # this program cannot calculate it
print(json.dumps(out))
