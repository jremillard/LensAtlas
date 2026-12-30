"""Zoom lens, 4 elements, 39.18 to 102.01 mm, f/4 to 8.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d8
    1: (4.02, 19.55, 9.09),
    2: (12.48, 11.08, 30.15),
    3: (16.39, 7.18, 50.78),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -6.70999e-06, -1.6325e-08, -2.37285e-11),
    5: (0.0, -0.00014807, -1.50662e-07, -2.20492e-08),
    6: (0.0, -3.45729e-05, -4.74119e-07, 1.00347e-08),
    8: (0.0, -2.34515e-05, 3.69171e-08, -1.35281e-10),
}  # fmt: skip


def rows(d4, d6, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (-31.02, 1.5, 1.80518),  # 1
        (-73.063, 1.72, None),
        (21.437, 5.1, 1.49176),
        (-62.262, d4, None),
        (-24.602, 7.0, 1.56907),  # 5
        (-13.407, d6, None),
        (-15.135, 1.5, 1.72916),
        (-133.724, d8, None),  # 8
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
