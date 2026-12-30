"""Zoom lens, 13 elements, 8.16 to 56 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 14
EPD = 0.41  # no value depends on it

POSITIONS = {  # d5, d13, d18, d23, d27
    1: (1.5, 34.022, 2.545, 0.2, 4.482654),
    2: (18.955, 16.57, 1.301, 1.436, 4.488255),
    3: (33.529, 2.0, 1.662, 1.065, 4.493515),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 4.322e-05, -1.5285e-08, -3.5514e-09),
    24: (0.0, 1.3948e-09, -1.8048e-07, 1.1347e-09),
}  # fmt: skip


def rows(d5, d13, d18, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (98.8042, 1.6, 1.85504),  # 1
        (54.8396, 5.5, 1.57098),
        (-213.9098, 0.2, None),
        (37.2379, 4.0, 1.57098),
        (95.3887, d5, None),  # 5
        (148.7751, 1.0, 1.62032),
        (15.5841, 5.6681, None),
        (-55.3588, 1.0, 1.59446),
        (49.9381, 0.2, None),
        (23.8741, 2.0, 1.85504),  # 10
        (92.611, 2.9929, None),
        (-27.3377, 1.0, 1.62032),
        (73.8028, d13, None),
        (0.0, 1.0, None),
        (19.7703, 3.8956, 1.59446),  # 15
        (-23.0023, 0.7798, None),
        (-15.3244, 1.0, 1.83945),
        (-85.7764, d18, None),
        (63.9107, 3.3787, 1.79196),
        (-25.2681, 0.2, None),  # 20
        (20.371, 3.8509, 1.62032),
        (-12.022, 1.0, 1.70605),
        (-93.529, d23, None),
        (9.8017, 1.8, 1.67158),
        (5.8851, 5.13, None),  # 25
        (0.0, 5.0, 1.51825),
        (0.0, d27, None),  # 27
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
