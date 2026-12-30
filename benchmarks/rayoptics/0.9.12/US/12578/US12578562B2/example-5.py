"""Zoom lens, 16 elements, 18.55 to 48.40001 mm, f/2.91 to 4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d8, d11, d17, d23, d28
    1: (38.74338, 8.57407, 2.01695, 8.14332, 2.96088, 20.351444),
    2: (1.50036, 10.83209, 1.74095, 0.0, 5.96253, 49.945013),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.71101e-06, 1.2606e-09, 4.60876e-12, -6.89613e-15),
    2: (-1.0, 7.33565e-06, -7.30032e-10, -1.36898e-11, 1.2874e-13),
    27: (0.0, -2.56022e-05, 1.92542e-07, -1.423e-09, 8.01684e-12),
    28: (0.0, -3.62729e-06, 1.98569e-07, -1.03741e-09, 4.87457e-12),
}  # fmt: skip


def rows(d5, d8, d11, d17, d23, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (108.3788, 2.8, 1.7431),  # 1
        (17.1763, 13.362, None),
        (-452.0642, 2.0, 1.49782),
        (29.1118, 7.1, 1.8),
        (99.4101, d5, None),  # 5
        (91.9942, 1.1, 1.78472),
        (50.8704, 3.8, 1.5168),
        (-60.5653, d8, None),
        (32.8199, 5.2, 1.5168),
        (-48.6591, 1.1, 1.66755),  # 10
        (265.9956, d11, None),
        (0.0, 2.687, None),
        (-53.745, 1.2, 1.83481),
        (66.3134, 0.2, None),
        (43.7109, 3.4, 1.72825),  # 15
        (-154.9801, 1.5, None),
        (0.0, d17, None),
        (87.5765, 5.9, 1.49782),
        (-23.9396, 1.1, 1.95375),
        (-38.0021, 0.2, None),  # 20
        (28.0976, 1.1, 1.95375),
        (19.4681, 6.2, 1.49782),
        (-95.1629, d23, None),
        (50.2834, 4.3, 1.80809),
        (-35.1704, 1.1, 1.90366),  # 25
        (34.1702, 5.42939, None),
        (-34.1324, 1.6, 1.82098),
        (-64.9656, d28, None),  # 28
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
print(json.dumps(out))
