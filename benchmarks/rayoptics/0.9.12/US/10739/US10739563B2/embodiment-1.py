"""Miniature camera lens, 6 elements, 4.216 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.48727, -0.015679677, 0.008019264, -0.011444014, 0.013155618, -0.009953527, 0.00315696, -0.000302371),
    2: (0.26592, -0.0316668, -0.000160131, 0.008476501, -0.00210839, -0.013744816, 0.007935942, -0.001589144),
    3: (-6.7831, 0.003845432, -0.043372882, 0.003964458, 0.035883338, -0.073211948, 0.032979293, -0.002527473),
    4: (11.818, -0.050518486, -0.034895198, -0.037502056, 0.059488189, -0.067070625, 0.027950604, -0.00116542),
    5: (51598.0, -0.082283565, -0.035557998, -0.06193705, -0.008103568, 0.027708723, 0.003729323, -0.002099883),
    6: (140730.0, -0.052563099, 0.037026639, -0.14111746, 0.15319543, -0.086849827, 0.021103861, -6.77618e-05),
    7: (3.1788, -0.04241634, 0.055766685, 0.076913687, -0.056560074, -0.012112734, 0.020566033, -0.00438485),
    8: (-0.31173, 0.006656439, -0.035174691, 0.062352111, -0.036407699, 0.018144165, -0.002919622, -6.3627e-05),
    9: (-10.666, 0.016462635, -0.20114366, 0.36210486, -0.43047879, 0.30186005, -0.11170221, 0.01672567),
    10: (2.9938, -0.16542439, 0.23624462, -0.2574593, 0.17146653, -0.063700031, 0.0124, -0.00099),
    11: (-11.945, -0.16542439, 0.031224405, -0.002289228, -0.000273283, 1.44e-05, 7.67e-06, -7.17e-07),
    12: (-3.5884, -0.10595481, 0.016450328, -0.002986962, 0.000317886, -1.76e-05, 4.15e-07, -3.65e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.86, 0.392, 1.6835),  # 1
    (2.265, 0.173, None),
    (2.458, 0.423, 1.514),
    (5.417, 0.341, None),
    (-667.122, 0.219, 1.7184),  # 5
    (-667.212, 0.23, None),
    (-2.829, 0.562, 1.53),
    (-1.476, 0.049, None),
    (-1.835, 0.25, 1.614),
    (-8.725, 0.194, None),  # 10
    (1.583, 1.202, 1.51),
    (1.806, 0.641, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.62, None),  # 14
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
