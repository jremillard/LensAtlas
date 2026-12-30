"""Miniature camera lens, 7 elements, 6.43 mm, f/1.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-3.04, 0.0134, -0.00259, 0.00385, -0.00373, 0.00228, -0.000857, 0.000193, -2.37e-05, 1.21e-06),
    2: (-20.7, -0.00816, 0.00578, -0.00243, 0.00117, -0.000862, 0.000503, -0.000171, 3.02e-05, -2.15e-06),
    3: (-23.0, -0.0296, 0.0157, -0.00613, 0.0029, -0.00194, 0.0011, -0.000387, 7.33e-05, -5.66e-06),
    4: (-8.03, -0.0214, 0.0133, -0.00808, 0.00605, -0.00345, 0.000858, 0.00017, -0.000142, 2.27e-05),
    5: (-24.5, -0.019, 0.00725, -0.019, 0.0209, -0.014, 0.00536, -0.000996, 2.22e-05, 1.32e-05),
    6: (59.2, -0.0254, 0.00903, -0.0112, 0.00564, -0.000883, -0.000418, 0.000256, -5.69e-05, 4.91e-06),
    7: (60.2, -0.0626, 0.0482, -0.0456, 0.0289, -0.0127, 0.00421, -0.000983, 0.000136, -7.96e-06),
    8: (-74.3, -0.0844, 0.0768, -0.0553, 0.0247, -0.00708, 0.00137, -0.000185, 1.6e-05, -6.51e-07),
    9: (42.6, -0.066, 0.0791, -0.0477, 0.0162, -0.00334, 0.000429, -3.35e-05, 1.46e-06, -2.73e-08),
    10: (-0.894, -0.00989, 0.0131, -0.00764, 0.00233, -0.000495, 8.37e-05, -9.75e-06, 6.31e-07, -1.66e-08),
    11: (-13.9, 0.044, -0.0245, 0.00691, -0.00157, 0.00026, -2.7e-05, 1.52e-06, -3.26e-08, -1.62e-10),
    12: (8.32, 0.039, -0.0168, 0.00309, -0.000354, 2.38e-05, -4.64e-07, -6.18e-08, 4.96e-09, -1.14e-10),
    13: (-42.3, -0.0477, 0.00532, 1.67e-05, -2.61e-05, -2.12e-06, 6.08e-07, -4.53e-08, 1.51e-09, -1.95e-11),
    14: (-5.35, -0.0313, 0.00619, -0.00103, 0.000127, -1.03e-05, 5.19e-07, -1.56e-08, 2.53e-10, -1.68e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.1816, 0.945, 1.55),  # 1
    (21.6765, 0.2434, None),
    (6.8169, 0.3158, 1.67),
    (3.9741, 0.5052, None),
    (25.338, 0.7192, 1.54),  # 5
    (-20.4012, 0.4526, None),
    (-16.0012, 0.5113, 1.67),
    (54.5748, 0.3364, None),
    (-37.8944, 0.8181, 1.55),
    (-4.7772, 0.1, None),  # 10
    (5.7874, 0.8255, 1.54),
    (11.6317, 0.8664, None),
    (4.583, 0.6, 1.54),
    (1.7826, 0.5228, None),
    (0.0, 0.21, 1.517),  # 15
    (0.0, 0.5285, None),  # 16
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
