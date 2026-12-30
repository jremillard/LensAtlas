"""Zoom lens, 8 elements, 36.1 to 68 mm, f/4.5 to 8.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (6.25, 9.65),
    2: (3.8, 21.01),
    3: (2.11, 35.71),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 4.4832392e-05, -1.4375166e-07, 4.0975466e-08),
    10: (0.0, 8.4290202e-05, 8.3688793e-07, 4.2091055e-09),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (17.13, 1.65, 1.713),  # 1
        (29.623, 1.44, None),
        (-16.542, 1.4, 1.783),
        (-54.538, 1.74, None),
        (-953.405, 2.15, 1.51742),  # 5
        (-16.088, 0.1, None),
        (87.9, 3.05, 1.57501),
        (-8.84, 1.5, 1.84666),
        (-14.882, d9, None),
        (-29.436, 2.49, 1.68893),  # 10
        (-14.413, 2.04, None),
        (-9.697, 1.35, 1.7725),
        (-35.161, 3.82, None),
        (-10.0, 1.43, 1.7725),
        (-17.141, d15, None),  # 15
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
