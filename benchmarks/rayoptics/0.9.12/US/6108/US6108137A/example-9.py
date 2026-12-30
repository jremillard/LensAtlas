"""Camera lens, 7 elements, 39 to 136 mm, f/4.33 to 10.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (1.0, 18.0031, 7.831004),
    2: (12.1212, 8.5086, 30.205412),
    3: (18.9293, 4.2247, 49.789501),
    4: (22.8092, 1.3, 73.640166),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.063, 6.7263e-05, -9.0884e-07, 6.0995e-08, -1.4398e-09),
    11: (-4.0744, 2.2711e-05, -4.8363e-08, 4.5123e-10, -2.7423e-13),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-35.8631, 1.0, 1.8061),  # 1
        (-68.7903, 0.1, None),
        (36.6795, 2.2, 1.48749),
        (-58.0225, d4, None),
        (0.0, 3.0, None),  # 5
        (-13.6114, 2.55, 1.48749),
        (33.2098, 0.1, None),
        (14.3999, 3.0, 1.8045),
        (8.1914, 3.3, 1.60602),
        (-15.4342, d10, None),  # 10
        (-55.7284, 2.0, 1.82027),
        (-43.9229, 4.0, None),
        (-15.5603, 1.0, 1.618),
        (671.4646, d14, None),  # 14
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
