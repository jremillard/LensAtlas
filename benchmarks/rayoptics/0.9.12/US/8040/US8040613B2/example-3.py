"""Zoom lens, 12 elements, 6.942 to 19.616 mm, f/3.72 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.35  # no value depends on it

POSITIONS = {  # d6, d11, d12, d17, d20, d27
    1: (0.80028, 6.16453, 4.46935, 5.74098, 1.35703, 0.599845),
    2: (6.50053, 1.00015, 3.93342, 3.17603, 3.92203, 0.600014),
    3: (10.23411, 1.00015, 0.19991, 1.39988, 5.69817, 0.599929),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -5.7459e-05, -5.565e-07, 1.1231e-08),
    6: (0.0, -6.7799e-05, -1.3399e-07, 6.5987e-09),
    13: (0.0, -0.00024541, -7.6539e-06, -4.0105e-08),
    14: (0.0, 0.00018427, -7.3705e-06, 0.0),
    18: (0.0747, -7.1817e-05, -8.6364e-06, 2.7686e-07),
}  # fmt: skip


def rows(d6, d11, d12, d17, d20, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (18.8005, 0.8, 2.00069),  # 1
        (8.5395, 1.8, None),
        (0.0, 7.4, 2.00069),
        (0.0, 0.2, None),
        (15.5119, 2.2, 1.76802),  # 5
        (-24.4048, d6, None),
        (-19.9886, 0.6, 1.755),
        (8.9315, 0.71, None),
        (-61.5185, 0.6, 1.755),
        (6.786, 1.35, 2.00069),  # 10
        (29.7103, d11, None),
        (0.0, d12, None),
        (8.1504, 2.5, 1.58313),
        (-12.5408, 0.2, None),
        (8.7465, 2.5, 1.568829),  # 15
        (-12.9663, 0.6, 1.90366),
        (8.5922, d17, None),
        (10.5314, 2.7, 1.59201),
        (-6.9443, 0.6, 2.00069),
        (-11.7412, d20, None),  # 20
        (-7.9335, 0.6, 2.00069),
        (8.0501, 2.3, 1.94595),
        (-19.7209, 0.5528, None),
        (0.0, 0.65, 1.54437),
        (0.0, 1.5, None),  # 25
        (0.0, 0.5, 1.5168),
        (0.0, d27, None),  # 27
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
