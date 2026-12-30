"""Video lens, 8 elements, 9.25 to 70 mm, f/2.4 to 1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d11, d14, d16
    1: (41.678, 3.0, 14.0, 7.0, 9.008856),
    2: (24.947, 19.821, 9.353, 11.647, 8.911065),
    3: (2.0, 42.768, 11.959, 9.041, 8.91103),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -0.00010698, 1.0683e-06, -4.2375e-08, 5.0598e-10, -2.9087e-12),
    10: (0.0, -2.7597e-05, 4.4716e-07, -9.8689e-09, 9.2844e-11, -3.2811e-13),
}  # fmt: skip


def rows(d4, d8, d11, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (44.739, 1.8, 1.84666),  # 1
        (26.058, 1.7, None),
        (27.829, 5.9, 1.7725),
        (-6754.929, d4, None),
        (-50.826, 1.2, 1.7725),  # 5
        (10.699, 2.8, None),
        (18.421, 3.4, 1.84666),
        (41.123, d8, None),
        (0.0, 1.9, None),
        (150.929, 3.3, 1.7425),  # 10
        (-45.612, d11, None),
        (40.447, 1.7, 1.84666),
        (15.287, 5.7, 1.691),
        (-28.959, d14, None),
        (0.0, 6.0, 1.5168),  # 15
        (0.0, d16, None),  # 16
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
