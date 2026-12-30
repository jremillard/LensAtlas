"""Miniature camera lens, 6 elements, 4.77 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-8.8811, -0.010443, -0.013666, -0.0057954, 0.012328, -0.011073, 0.0028946),
    3: (-20.0, -0.029764, -0.024569, 0.011569, -0.00018497, -0.0026615, 0.00070797),
    4: (-19.484, 0.0067322, -0.011258, 0.0042964, -0.0032398, 0.0020011, -0.00035136),
    5: (-7.3338, 0.028978, -0.0082659, 0.00093716, -0.0022782, 0.0016124, -0.0002907),
    6: (-20.0, -0.037272, 0.0065581, 0.0059313, -0.00094282, -1.7093e-05, 0.0),
    7: (3.0, -0.029647, -0.0048735, 0.001699, -0.00076413, 0.00036007, 0.0),
    8: (-11.005, 0.019504, -0.0047631, -0.0042898, 0.0017401, -0.00024335, 7.6975e-06),
    9: (-3.2958, 0.016634, -0.00046373, 9.4314e-05, 7.2497e-06, 9.5942e-06, 0.0),
    10: (-3.3264, 0.025057, 0.00029248, 8.016e-05, 4.852e-05, -1.8129e-05, 0.0),
    11: (-4.018, -0.0087835, 0.011656, -0.0017779, 0.00026538, -4.9482e-05, 3.2003e-06),
    12: (-1.0, -0.054704, 0.0042411, 0.00036467, -5.1759e-05, -2.6529e-06, 4.1506e-07),
    13: (-4.7185, -0.030035, 0.0043927, -0.00047339, 2.4138e-05, -1.1333e-07, -3.8761e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.002, None),  # 1
    (4.878, 0.893, 1.544),
    (-2.744, 0.062, None),
    (2.959, 0.225, 1.632),
    (1.496, 0.632, None),  # 5
    (88.752, 0.65, 1.544),
    (88.67, 0.288, None),
    (-5.157, 0.689, 1.544),
    (-0.959, 0.1, None),
    (-0.855, 0.265, 1.632),  # 10
    (-1.121, 0.124, None),
    (4.226, 0.632, 1.544),
    (1.163, 1.0, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.73, None),  # 15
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
