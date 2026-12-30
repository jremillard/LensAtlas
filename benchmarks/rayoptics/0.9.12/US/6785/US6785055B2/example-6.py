"""Zoom lens, 11 elements, 32.5 to 43.982 mm, f/3 to 2.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9, d12, d17, d25
    1: (4.0, 0.7, 13.0, 6.0, 9.7, 0.591),
    2: (6.825, 3.056, 7.819, 11.2, 4.5, 0.591),
    3: (9.852, 4.139, 3.709, 15.2, 0.5, 0.591),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.0, 4.0641e-06, 3.0482e-10, 6.8891e-12),
}  # fmt: skip


def rows(d4, d7, d9, d12, d17, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (54.423, 3.5, 1.5251),  # 1
        (26.005, 12.7, None),
        (-38.275, 1.6, 1.5168),
        (89.42, d4, None),
        (321.559, 6.3, 1.7725),  # 5
        (-27.94, 1.6, 1.7552),
        (-47.029, d7, None),
        (37.124, 4.6, 1.7725),
        (519.3, d9, None),
        (0.0, 7.5, None),  # 10
        (-46.283, 1.5, 1.48749),
        (38.554, d12, None),
        (648.408, 4.5, 1.618),
        (-52.643, 1.6, 1.80518),
        (85.586, 3.0, None),  # 15
        (-1862.891, 7.0, 1.4931),
        (-34.588, d17, None),
        (127.941, 4.8, 1.48749),
        (-96.723, 0.3, None),
        (51.305, 5.7, 1.58913),  # 20
        (-456.84, 11.0, None),
        (0.0, 25.0, 1.5168),
        (0.0, 5.0, None),
        (0.0, 3.0, 1.50847),
        (0.0, d25, None),  # 25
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
