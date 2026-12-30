"""Zoom lens, 14 elements, 7.98 to 45.18 mm, f/3.4 to 5.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.4  # no value depends on it

POSITIONS = {  # d8, d14, d27, d33
    1: (0.601, 11.355, 1.02, 0.501204),
    2: (6.314, 5.642, 9.213, 0.50315),
    3: (11.006, 0.95, 18.485, 0.499761),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -7.1259357e-07, -9.6542695e-06, 1.4551445e-06, -4.5506399e-08),
    16: (0.0, -7.6551995e-05, -1.5120307e-06, 1.955891e-07, -6.4952426e-09),
    27: (0.0, 9.4322697e-05, 7.9638893e-06, -4.616119e-07, 9.883202e-09),
    28: (0.0, -0.00035458126, 4.703587e-05, -2.8202467e-06, 3.9484035e-08),
    29: (0.0, 0.00021104642, 4.9241586e-05, -3.5707683e-06, 5.3790285e-08),
}  # fmt: skip


def rows(d8, d14, d27, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (50.29, 0.8, 1.92286),  # 1
        (23.049, 2.3, None),
        (0.0, 11.4, 1.883),
        (0.0, 0.1, None),
        (39.492, 1.825, 1.62299),  # 5
        (-51.788, 0.1, None),
        (15.124, 1.855, 1.497),
        (79.041, d8, None),
        (62.108, 0.8, 1.7725),
        (6.391, 2.024, None),  # 10
        (-7.501, 0.7, 1.58913),
        (10.339, 0.01, 1.514),
        (10.339, 1.511, 1.8466),
        (-47.554, d14, None),
        (0.0, 1.0, None),  # 15
        (16.369, 4.81, 1.6935),
        (-7.996, 0.01, 1.514),
        (-7.996, 0.7, 1.84666),
        (-16.577, 0.1, None),
        (0.0, 10.0, None),  # 20
        (0.0, 1.689, None),
        (27.523, 2.018, 1.497),
        (-42.954, 3.5, None),
        (-13.982, 0.7, 1.84666),
        (35.715, 0.641, None),  # 25
        (11.744, 2.5, 1.81359),
        (31.014, d27, None),
        (38.595, 2.447, 1.53048),
        (-17.832, 0.432, None),
        (0.0, 0.5, 1.5168),  # 30
        (0.0, 2.0, None),
        (0.0, 0.5, 1.5168),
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
