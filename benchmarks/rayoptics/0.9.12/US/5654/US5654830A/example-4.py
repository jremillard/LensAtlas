"""Zoom lens, 5 elements, 36.3 to 70.2 mm, f/4.1 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (10.7227, 10.892519),
    2: (2.6825, 46.068011),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.00042268, -4.7355e-07, -9.9212e-09, 5.6471e-10, -9.6516e-12),
    2: (0.0, -0.00033027, 1.0777e-06, 2.8897e-08, -7.3282e-11, -2.3293e-12),
    7: (0.0, 2.6222e-05, -4.0884e-07, 1.3422e-08, -2.6062e-10, -4.8987e-12),
    8: (0.0, -3.6444e-05, -4.173e-08, -2.7254e-08, 5.603e-10, -7.7202e-12),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (46.6136, 2.07, 1.80518),  # 1
        (19.0365, 2.08, None),
        (65.9753, 1.84, 1.69895),
        (166.6962, 3.24, 1.58913),
        (-11.4145, 1.0, None),  # 5
        (0.0, d6, None),
        (-23.104, 3.099, 1.58423),
        (-16.7126, 4.78, None),
        (-9.9056, 1.88, 1.83481),
        (-27.443, d10, None),  # 10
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
print(json.dumps(out))
