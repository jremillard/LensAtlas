"""Zoom lens, 7 elements, 36 to 77.6 mm, f/3.9 to 5.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13
    1: (26.37475, 46.7185),
    2: (13.12126, 57.072084),
    3: (0.99988, 77.48311),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -5.3671e-06, 1.5821e-08, -1.8315e-10, 7.7828e-14),
}  # fmt: skip


def rows(d5, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (86.9956, 1.6, 1.772789),  # 1
        (19.1, 0.06, 1.49712),
        (18.5101, 7.6, None),
        (23.4458, 2.5, 1.860741),
        (30.723, d5, None),  # 5
        (26.7554, 3.25, 1.58913),
        (-90.4215, 1.5, None),
        (19.2914, 5.2, 1.5168),
        (156.1833, 0.75, None),
        (-53.4296, 3.4, 1.7552),  # 10
        (17.9342, 2.1, None),
        (-348.0171, 2.45, 1.68893),
        (-26.3312, d13, None),  # 13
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
