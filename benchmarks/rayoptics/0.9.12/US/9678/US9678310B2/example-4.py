"""Miniature camera lens, 6 elements, 4 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.6867724, 0.311766, -0.14930332, 0.17504183, -0.085732546, 0.16208774, -0.30035684),
    3: (106.0641, -0.038781814, 0.20910481, -0.198541, -0.12898235, 0.12956948, -0.28085047),
    4: (-175.15826, 0.11785485, 0.11554505, 0.36431461, -1.177086, 1.04923, -0.61806181),
    5: (5.0856043, 0.035888263, 0.18292402, 0.054039908, -0.34390106, 0.50461465, 0.41455242),
    6: (-450.00559, -0.42967593, -0.07872439, 0.31271252, -0.43734148, 1.0916784, 0.95251613),
    7: (89.111829, -0.30460387, -0.12351341, 0.25016114, 0.002614905, 0.25484908, 0.53657077),
    8: (51.118472, -0.096634327, -0.044717695, -0.24893022, 0.089553971, 0.012207775, -0.0054313761),
    9: (1.9974438, -0.0033887166, 0.0079466818, -0.1874897, 0.065975151, 0.03859408, 0.0021027712),
    10: (0.086332365, 0.079464707, -0.00027323299, -0.0057513127, 0.0061913902, 0.0056036573, -0.0031744398),
    11: (-5.4955726, -0.10388535, 0.1289578, -0.12652192, 0.066704873, -0.018282427, 0.0017661958),
    12: (-11.130744, -0.10314252, -0.008372621, 0.014326135, -0.0010472867, -0.00024046169, -6.503089e-06),
    13: (-58.582439, -0.092038345, 0.01556669, -0.0048717366, 0.0015445189, -0.00036152741, 1.533088e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.21, None),  # 1
    (1.152778, 0.303593, 1.51),
    (10.159658, 0.077275, None),
    (6.219245, 0.10433, 1.65),
    (2.353031, 0.354965, None),  # 5
    (-8.266512, 0.123829, 1.63),
    (-9.8932, 0.643763, None),
    (-7.130996, 0.292307, 1.54),
    (-2.086276, 0.534767, None),
    (-1.378463, 0.183911, 1.54),  # 10
    (-0.920547, 0.233322, None),
    (-1.368934, 0.148256, 1.54),
    (2.390504, 0.197715, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.483, None),  # 15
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
