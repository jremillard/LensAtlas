"""Miniature camera lens, 6 elements, 4.03 mm, f/2.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (1.098, -0.045211, 0.035294, -0.20877, 0.24029, -0.16567, -0.0059039, 0.0),
    3: (-20.0, -0.14001, 0.092592, 0.2203, -0.47114, 0.32434, -0.086034, 0.0),
    4: (-20.0, -0.15715, 0.23865, 0.20588, -0.66882, 0.65102, -0.21579, 0.0),
    5: (-13.768, -0.046731, 0.13647, 0.20905, -0.67862, 0.73957, -0.25157, 0.0),
    6: (-3.2291, -0.1942, -0.31034, 0.78752, -1.9529, 2.0842, -0.70655, 0.015015),
    7: (-20.0, -0.16097, -0.212, 0.5806, -1.043, 0.93308, -0.34125, 0.03984),
    8: (-4.93, -0.15188, 0.16056, -0.079702, 0.018006, -0.007314, 0.00030253, 0.0),
    9: (-1.3143, -0.033776, 0.19571, -0.40037, 0.44027, -0.2498, 0.068178, -0.0070831),
    10: (-1.108, 0.026799, -0.056097, 0.019952, -0.0024628, 9.0069e-05, -1.536e-08, 0.0),
    11: (-15.351, -0.052903, -0.040519, 0.027397, -0.008708, 0.0024376, -0.00045172, 3.3211e-05),
    12: (-34.822, -0.073977, -0.03106, 0.030432, -0.008335, 0.0010403, -5.2007e-05, 1.3029e-07),
    13: (-10.071, -0.055929, 0.014031, -0.0015263, -0.00030284, 0.00013317, -1.7384e-05, 8.0751e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.268, None),  # 1
    (1.567, 0.559, 1.544),
    (-65.703, 0.041, None),
    (-8.324, 0.279, 1.65),
    (5.719, 0.503, None),  # 5
    (23.407, 0.24, 1.614),
    (21.266, 0.321, None),
    (-1.401, 0.62, 1.544),
    (-0.959, 0.2, None),
    (-6.921, 0.32, 1.634),  # 10
    (51.026, 0.051, None),
    (1.556, 0.589, 1.535),
    (1.0, 0.6, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.715, None),  # 15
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
