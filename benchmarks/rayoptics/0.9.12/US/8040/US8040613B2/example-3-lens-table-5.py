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
    1: (0.80029, 6.16453, 4.46935, 5.74098, 1.35702, 0.599371),
    2: (6.50054, 1.00015, 3.93342, 3.17603, 3.92202, 0.599548),
    3: (10.23412, 1.00015, 0.19991, 1.39988, 5.69816, 0.599453),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -5.7434e-05, -5.5788e-07, 1.1629e-08),
    6: (0.0, -6.7666e-05, -1.33e-07, 6.9285e-09),
    13: (0.0, -0.00024404, -7.4662e-06, -4.1953e-08),
    14: (0.0, 0.00018635, -7.211e-06, 0.0),
    18: (-0.0849, -5.4107e-05, -8.4565e-06, 2.7453e-07),
}  # fmt: skip


def rows(d6, d11, d12, d17, d20, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (18.8189, 0.8, 2.000694),  # 1
        (8.5437, 1.8, None),
        (0.0, 7.4, 2.000694),
        (0.0, 0.2, None),
        (15.5104, 2.2, 1.76802),  # 5
        (-24.4098, d6, None),
        (-19.9912, 0.6, 1.755),
        (8.9271, 0.71, None),
        (-61.6899, 0.6, 1.755),
        (6.7805, 1.35, 2.000694),  # 10
        (29.6842, d11, None),
        (0.0, d12, None),
        (8.149, 2.5, 1.58313),
        (-12.5528, 0.2, None),
        (8.7443, 2.5, 1.568829),  # 15
        (-13.0122, 0.6, 1.903658),
        (8.5865, d17, None),
        (10.5303, 2.7, 1.59201),
        (-6.9399, 0.6, 2.000694),
        (-11.7369, d20, None),  # 20
        (-7.9336, 0.6, 2.000694),
        (8.0501, 2.3, 1.945944),
        (-19.7207, 0.5528, None),
        (0.0, 0.65, 1.54437),
        (0.0, 1.5, None),  # 25
        (0.0, 0.5, 1.516798),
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
