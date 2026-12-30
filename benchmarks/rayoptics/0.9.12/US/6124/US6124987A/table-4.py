"""Zoom lens, 5 elements, 6.91068 to 13.7493 mm, f/3.8 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.34  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13
    1: (16.10659, 6.45415, 0.97467, 0.964013),
    2: (6.38314, 6.45415, 3.11298, 0.960745),
    3: (1.54433, 6.45415, 5.23011, 0.955707),
    4: (16.10659, 6.14064, 1.28558, 0.964355),
    5: (6.38314, 5.95247, 3.61017, 0.961598),
    6: (1.54433, 5.74784, 5.93037, 0.957125),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.062688, 0.000105326, 8.5942e-08, 2.45358e-08),
    8: (0.002297, -0.000739471, -5.26376e-05, -7.57457e-07),
    9: (0.005156, 0.00303835, 0.000134683, 2.61054e-05),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (17.92282, 0.8, 1.806104),  # 1
        (5.91626, 3.106986, None),
        (7.50599, 1.885743, 1.803701),
        (9.58776, d4, None),
        (0.0, 1.92092, None),  # 5
        (4.47326, 2.302781, 1.766277),
        (-23.9138, 0.391185, None),
        (-37.05972, 0.8, 1.80645),
        (5.37284, d9, None),
        (19.87692, 1.598789, 1.5491),  # 10
        (-78.0983, d11, None),
        (0.0, 2.9, 1.5168),
        (0.0, d13, None),  # 13
    ]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_g1"] = focal_length(build(table[0:4], first=1))
out["f_g2"] = focal_length(build(table[4:11], first=5))
out["f_e5"] = focal_length(build(table[9:11], first=10))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
