"""Zoom lens, 17 elements, 7.8 to 74.5 mm, f/2.17 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.39  # no value depends on it

POSITIONS = {  # d5, d14, d25, d31, d33
    1: (1.0, 33.775, 2.361, 1.0, 2.274872),
    2: (38.466, 3.11, 8.69, 8.826, 2.274607),
    3: (63.228, 1.0, 18.107, 2.802, 2.277702),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 1.1027e-05, -3.9875e-09, -5.3394e-11),
    24: (0.0, -0.0007352, 3.7052e-06, -2.7495e-07),
    25: (0.0, -0.00016554, 9.7331e-06, -1.6502e-07),
    31: (0.0, -1.0302e-05, -1.7042e-07, 1.6382e-09),
}  # fmt: skip


def rows(d5, d14, d25, d31, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (133.331, 1.0, 1.84894),  # 1
        (70.39, 5.416, 1.4931),
        (-597.775, 0.1, None),
        (63.909, 4.632, 1.4931),
        (682.906, d5, None),  # 5
        (30.052, 0.8, 1.7545),
        (10.921, 7.918, None),
        (-21.486, 2.383, 1.84844),
        (-14.983, 0.8, 1.66983),
        (23.472, 0.1, None),  # 10
        (21.626, 4.584, 1.84791),
        (-34.973, 0.919, None),
        (-21.013, 0.8, 1.7985),
        (-56.826, d14, None),
        (0.0, 0.8, None),  # 15
        (9.323, 4.442, 1.4931),
        (116.438, 1.398, None),
        (9.532, 2.748, 1.4931),
        (-234.166, 0.323, None),
        (-37.057, 0.8, 1.68108),  # 20
        (11.49, 0.1, None),
        (10.262, 1.301, 1.7985),
        (14.389, 0.629, None),
        (54.649, 0.8, 1.71944),
        (16.014, d25, None),  # 25
        (21.695, 1.901, 1.7545),
        (-170.024, 0.813, None),
        (-21.114, 1.909, 1.7545),
        (-11.436, 0.173, None),
        (-11.07, 6.0, 1.78472),  # 30
        (-21.499, d31, None),
        (0.0, 3.0, 1.5168),
        (0.0, d33, None),  # 33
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
