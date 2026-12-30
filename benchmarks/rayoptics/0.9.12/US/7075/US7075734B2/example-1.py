"""Zoom lens, 5 elements, 2.38 to 6.71 mm, f/2.97 to 5.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.12  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (5.14929, 2.44306, 0.72975),
    2: (0.5365, 7.37249, 0.72975),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    1: (0.0, 0.0, 0.004208, 0.00014887, -0.00011873, 1.8007e-05),
    6: (-1.9643, 0.0, -0.0048059, 0.0079972, -0.0073921, 0.0022593),
    8: (0.0, -1.0149e-06, -1.0505e-07, -1.5937e-07, -1.9937e-08, 1.4122e-07),
    11: (15.8196, 0.0, -0.00718, 0.00106, -0.00017395, -1.2324e-05),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (278.4089, 0.4, 1.83481),  # 1
        (2.18598, 0.8, None),
        (3.03431, 0.8, 1.80518),
        (7.1981, d4, None),
        (0.0, 0.2, None),  # 5
        (3.03744, 0.8, 1.7725),
        (-12.63804, 0.0, 10001.0),
        (-12.63804, 0.05, None),
        (3.49472, 0.8, 1.72047),
        (1.6437, d10, None),  # 10
        (10.36775, 0.8, 1.58313),
        (-5.41266, 0.2, None),
        (0.0, 1.2, 1.54437),
        (0.0, d14, None),  # 14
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
                coefs=[*terms],  # starts with r^2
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
