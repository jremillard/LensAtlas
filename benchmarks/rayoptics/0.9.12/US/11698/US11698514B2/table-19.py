"""Miniature camera lens, 6 elements, 5.99 mm, f/2.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.2971, 0.012588, -0.028891, 0.12547, -0.26917, 0.35358, -0.28515, 0.13774, -0.036309, 0.0039392),
    2: (45.0311, -0.018988, 0.19259, -0.47146, 0.76497, -0.84575, 0.59915, -0.25759, 0.061899, -0.0065153),
    3: (-49.1425, -0.10499, 0.42638, -0.97235, 1.5445, -1.7196, 1.2908, -0.61594, 0.17106, -0.02141),
    4: (-75.8084, 0.041534, 0.0044455, -0.054133, -0.1243, 0.72954, -1.4572, 1.503, -0.78901, 0.16506),
    5: (-11.722, -0.072504, -0.1237, 1.282, -7.2468, 19.616, -31.829, 31.195, -17.187, 4.1458),
    6: (-64.6233, -0.40133, 1.5357, -2.9873, 0.13949, 10.817, -21.373, 18.408, -7.1176, 0.86947),
    7: (-41.768, -0.32459, 0.48365, 2.3487, -17.265, 51.045, -82.161, 74.818, -36.386, 7.3789),
    8: (-10.8776, -0.24849, 0.42053, -0.37297, -0.1839, 1.8599, -3.2729, 2.6708, -1.0665, 0.16838),
    9: (0.0, -0.0096849, -0.0059005, -0.022896, 0.0516, -0.023536, -0.0041042, 0.0061883, -0.0017573, 0.00016584),
    10: (0.0, 0.0070968, 0.012535, -0.071273, 0.10218, -0.079456, 0.037582, -0.010847, 0.0017525, -0.00012093),
    11: (-29.9995, -0.073752, 0.092067, -0.087796, 0.05961, -0.027529, 0.0084124, -0.0016563, 0.00019136, -9.7503e-06),
    12: (0.0, -0.12544, 0.12408, -0.11195, 0.071521, -0.030882, 0.0088104, -0.0015935, 0.00016411, -7.2129e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5237, 1.0589, 1.55),  # 1
    (-28.2231, 0.1149, None),
    (-15.6636, 0.24, 1.67),
    (3.9027, 0.5986, None),
    (-5.3627, 0.2801, 1.67),  # 5
    (-2.7145, 0.0595, None),
    (-4.8484, 0.2458, 1.55),
    (7.0231, 0.7309, None),
    (-7.3808, 0.3, 1.55),
    (610.462, 0.6, None),  # 10
    (-445.5291, 0.5334, 1.64),
    (12.3551, 0.043, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.5248, None),  # 14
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
