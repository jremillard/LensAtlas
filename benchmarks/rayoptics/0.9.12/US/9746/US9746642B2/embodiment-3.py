"""Miniature camera lens, 5 elements, 3.898 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.25816, -0.010152, 0.017388, -0.10433, 0.12506, -0.10026, 0.018468),
    3: (-71.599, -0.0011827, -0.054963, -0.033789, 0.099281, -0.12487, 0.047504),
    5: (-24.59, 0.036366, -0.041954, 0.035901, 0.0236, -0.060953, -0.0082438),
    6: (76.768, -0.10482, -0.018911, 0.155, -0.058127, 0.051986, -0.036852),
    7: (-60.861, -0.086787, 0.0056176, 0.055537, -0.068064, 0.051767, -0.0057525),
    8: (-18.129, 0.028585, -0.076967, -0.00041065, -0.0078488, 0.015181, -0.025219),
    9: (1.2695, 0.13159, -0.076516, 0.05114, -0.010528, -0.009851, 0.0069349),
    10: (-14.928, -0.10899, 0.010952, 0.0056367, -0.00079019, -0.00010884, 1.8139e-05),
    11: (-5.2291, -0.072029, 0.02177, -0.005822, 0.00093019, -8.1486e-05, 3.3726e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.15, None),  # 1
    (1.7323, 0.6539, 1.5441),
    (-5.4809, 0.0861, None),
    (0.0, 0.24, 1.6504),
    (2.7506, 0.2968, None),  # 5
    (-8.0944, 0.398, 1.5441),
    (-3.0946, 0.1901, None),
    (-1.8626, 0.36, 1.6504),
    (-2.0644, 0.6111, None),
    (2.1049, 0.6953, 1.5348),  # 10
    (1.2477, 0.2738, None),
    (0.0, 0.15, 1.5168),
    (0.0, 0.6741, None),  # 13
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
