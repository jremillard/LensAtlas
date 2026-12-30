"""Miniature camera lens, 6 elements, 4.178 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.16038, 0.004484546, 0.004982746, -0.017510993, 0.011639438, -0.008656395, 0.003601218, -0.00169),
    2: (2.1487, -0.036960961, -0.059103485, 0.045428214, 0.009518569, -0.012886621, 0.002276203, -0.00225724),
    3: (0.70832, 0.008402253, -0.037200088, 0.001259001, 0.039965322, -0.023894381, -4.30939e-05, 0.002591397),
    4: (-19.61, -0.010291852, 0.022015947, -0.1283294, 0.074750574, 0.016055352, -0.013929935, 0.001538762),
    5: (13.97, -0.082006642, 0.001106722, -0.043824034, -0.032721162, 0.090189111, -0.030673901, -0.001904271),
    6: (-4.9642, -0.010974345, 0.025970843, -0.1378094, 0.20073979, -0.12629022, 0.034507977, -0.002794968),
    7: (35.262, -0.01207044, -0.021197834, 0.069084953, -0.057699733, 3.56113e-05, 0.0274, -0.0118),
    8: (24.231, -0.024776789, -0.069109162, 0.13161033, -0.095670415, 0.042229208, -0.00708, -0.00016),
    9: (-64.08, 0.11838219, -0.28704065, 0.39159464, -0.43898494, 0.305, -0.116, 0.0181),
    10: (-359.24, -0.088665496, 0.20232308, -0.26389941, 0.175, -0.065, 0.0127, -0.001),
    11: (-6.925, -0.088665496, 0.028978918, -0.003522646, 3.18121e-05, 4.51707e-05, 2.64e-06, -9.63e-07),
    12: (-5.0813, -0.12798799, 0.01684142, -0.002720052, 0.000184, 3.14e-06, -7.17e-07, -2.74e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.048, 0.302, 1.4693),  # 1
    (2.599, 0.044, None),
    (3.297, 0.442, 1.7254),
    (13.454, 0.048, None),
    (4.979, 0.531, 2.0622),  # 5
    (2.681, 0.21, None),
    (8.007, 0.491, 1.5896),
    (-7.282, 0.411, None),
    (-3.61, 0.333, 1.6431),
    (-7.919, 0.247, None),  # 10
    (1.122, 0.865, 1.4839),
    (1.05, 0.609, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.611, None),  # 14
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
