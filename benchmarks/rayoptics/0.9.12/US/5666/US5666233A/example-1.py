"""Zoom lens, 5 elements, 38 to 105 mm, f/4.6 to 9.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (14.962, 7.4),
    2: (6.788, 30.8),
    3: (1.881, 69.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00015355, 2.8713e-07, -1.1664e-08, 1.7026e-10),
    2: (0.0, -8.7802e-05, 1.0008e-06, -1.4221e-08, 2.4843e-10),
    7: (0.0, 4.9248e-05, 3.5246e-07, 3.3345e-09, 0.0),
    8: (0.0, 1.7051e-06, 5.0487e-08, -9.0931e-10, 0.0),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (46.795, 2.0, 1.49241),  # 1
        (42.131, 2.2, None),
        (128.261, 2.5, 1.72342),
        (17.008, 8.9, 1.58913),
        (-15.623, 1.0, None),  # 5
        (0.0, d6, None),
        (-40.211, 3.0, 1.58423),
        (-24.142, 4.7, None),
        (-11.178, 1.8, 1.741),
        (-44.202, d10, None),  # 10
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
