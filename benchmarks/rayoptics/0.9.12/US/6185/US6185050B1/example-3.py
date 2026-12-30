"""Zoom lens, 6 elements, 22.76 to 58.47 mm, f/3.9 to 10.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (10.1, 3.594626),
    2: (6.04, 14.430431),
    3: (3.1, 34.571113),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.43102, -0.0001468, 2.4434e-06, -7.7106e-08, -2.1967e-10, 0.0),
    4: (-0.080506, 7.5166e-05, 4.9071e-06, -7.313e-08, 0.0, 0.0),
    7: (-0.020847, 7.6625e-05, 3.8347e-06, -6.081e-08, -1.5587e-08, 6.9708e-10),
    8: (48.535, 0.0001755, 3.327e-06, -2.1022e-07, 3.5096e-09, -2.0421e-11),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.0, 1.834),  # 1
        (35.08, 0.9, None),
        (36.014, 1.5, 1.583),
        (35.462, 5.88, None),
        (15.665, 0.8, 1.834),  # 5
        (11.502, 3.33, 1.48749),
        (-10.284, d7, None),
        (-81.497, 1.7, 1.497),
        (-92.585, 5.55, None),
        (-8.381, 1.2, 1.7725),  # 10
        (-30.243, d11, None),  # 11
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
