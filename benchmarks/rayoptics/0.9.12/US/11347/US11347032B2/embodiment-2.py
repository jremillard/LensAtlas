"""Miniature camera lens, 6 elements, 3.657 mm, f/1.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.27253, -0.00028494, 0.10318, -0.38641, 0.88074, -1.1033, 0.72812, -0.20135),
    2: (7.16, -0.19397, -0.022936, -0.44896, 1.9565, -3.2834, 2.6209, -0.89118),
    3: (-7.4692, -0.1795, -0.028475, 0.22423, 0.8743, -2.5627, 2.5556, -0.92178),
    4: (18.992, -0.10107, 0.16629, -0.7483, 4.4805, -10.891, 12.218, -5.127),
    5: (99.0, -0.22392, 1.0236, -6.5259, 21.718, -41.542, 42.22, -17.467),
    6: (68.304, -0.4247, 1.7356, -6.5197, 14.537, -19.704, 14.823, -4.5937),
    7: (-25.218, -0.48506, 1.2834, -2.9604, 4.6948, -4.9364, 3.0383, -0.80873),
    8: (-9.1529, -0.38622, 0.52909, -0.62478, 0.54076, -0.26004, 0.054298, -0.0026649),
    9: (-68.499, 0.032494, -0.17306, -0.094959, 0.2689, -0.21207, 0.079395, -0.011399),
    10: (-12.424, 0.44574, -0.65723, 0.39253, -0.13057, 0.024344, -0.0022258, 6.9115e-05),
    11: (1.6038, 0.075015, -0.19852, 0.13961, -0.046043, 0.0081563, -0.00074978, 2.7948e-05),
    12: (-11.915, -0.17198, 0.10182, -0.039318, 0.009241, -0.001464, 0.00015788, -8.2418e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.314, 0.805, 1.5439),  # 1
    (2.848, 0.056, None),
    (4.591, 0.225, 1.6607),
    (4.116, 0.233, None),
    (73.157, 0.21, 1.5439),  # 5
    (10.146, 0.124, None),
    (5.299, 0.28, 1.6349),
    (6.044, 0.357, None),
    (5.287, 0.56, 1.5439),
    (-1.371, 0.047, None),  # 10
    (-4.612, 0.297, 1.5348),
    (1.122, 0.2, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.576, None),  # 14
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
