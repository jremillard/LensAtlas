"""Zoom lens, 5 elements, 39.19 to 102 mm, f/4 to 8.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9
    1: (4.02, 14.08, 12.623077),
    2: (9.86, 8.22, 34.013498),
    3: (12.55, 5.53, 55.42689),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 5.16051e-06, -2.76735e-08, 6.20461e-10),
    2: (0.0, 1.51644e-05, -3.1647e-08, 9.0435e-10),
    5: (0.0, -0.000237346, -1.96777e-06, -4.43798e-08),
    7: (0.0, -5.351e-06, -5.1536e-08, 4.84101e-09),
    8: (0.0, 7.03969e-05, 1.37935e-06, -3.92132e-09),
    9: (0.0, -2.51051e-06, 2.90215e-07, -1.64928e-09),
}  # fmt: skip


def rows(d4, d7, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-119.743, 1.5, 1.58547),  # 1
        (86.164, 2.4, None),
        (14.695, 4.27, 1.48749),
        (165.302, d4, None),
        (-19.702, 1.5, 1.744),  # 5
        (485.91, 5.4, 1.56883),
        (-9.399, d7, None),
        (-11.193, 1.5, 1.72916),
        (-53.182, d9, None),  # 9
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
