"""Zoom lens, 8 elements, 1 to 2.773 mm, f/3.61 to 5.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d16, d17
    1: (1.4747, 0.0, 1.56968),
    2: (0.3334, 0.2148, 2.214735),
    3: (0.0325, 0.3719, 2.686564),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 0.109922, 0.0842904, 0.115588, 0.15307),
}  # fmt: skip


def rows(d7, d16, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (2.3395, 0.0648, 1.79631),  # 1
        (0.8014, 0.2227, None),
        (3.724, 0.0012, 1.49521),
        (2.4357, 0.0648, 1.77279),
        (1.0595, 0.168, None),  # 5
        (1.1807, 0.1457, 1.80458),
        (3.3328, d7, None),
        (0.8342, 0.1457, 1.58913),
        (-11.7341, 0.0648, None),
        (0.0, 0.0162, None),  # 10
        (0.7653, 0.1134, 1.51823),
        (3.4769, 0.0405, None),
        (-2.7268, 0.2389, 1.79504),
        (0.6045, 0.0445, None),
        (1.3878, 0.1498, 1.60342),  # 15
        (-1.3877, d16, None),
        (0.0, d17, None),  # 17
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
