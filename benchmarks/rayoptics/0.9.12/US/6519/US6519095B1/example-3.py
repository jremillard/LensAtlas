"""Zoom lens, 8 elements, 39.322 to 151.378 mm, f/4.58 to 12.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d17
    1: (1.866, 10.544, 7.234449),
    2: (6.43, 4.842, 26.916231),
    3: (10.05, 0.86, 66.020312),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.00012163, -3.817e-06, 4.6157e-07, -1.4655e-08),
    14: (0.0, -3.3546e-06, 2.1515e-07, -2.4505e-12, -8.0695e-11),
    16: (0.0, 8.2952e-05, 7.6254e-07, -1.6051e-08, 2.3594e-10),
}  # fmt: skip


def rows(d4, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (11.733, 3.35, 1.497),  # 1
        (-33.28, 0.1, None),
        (-35.98, 1.15, 1.7725),
        (59.514, d4, None),
        (-34.69, 1.0, 1.8061),  # 5
        (32.528, 0.1, None),
        (30.064, 1.5, 1.68893),
        (-83.165, 1.0, None),
        (0.0, 2.395, None),
        (128.061, 2.09, 1.497),  # 10
        (-13.458, d11, None),
        (-13.622, 1.0, 1.7725),
        (-38.242, 0.468, None),
        (-38.789, 2.788, 1.78472),
        (-17.141, 1.4, None),  # 15
        (-10.808, 1.1, 1.72916),
        (-52.968, d17, None),  # 17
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
