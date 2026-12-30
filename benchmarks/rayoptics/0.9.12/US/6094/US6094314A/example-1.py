"""Zoom lens, 2 elements, 4.55 to 10 mm, f/2.8 to 3.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.23  # no value depends on it

POSITIONS = {  # d2, d5, d8
    1: (44.3759, 5.9391, 9.69),
    2: (23.9531, 7.809, 9.69),
    3: (12.5747, 10.1, 9.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.3432433, -7.083788e-06, -7.321164e-07, 4.050794e-09, -1.706982e-11),
    4: (18.93336, -0.001066922, -2.108772e-05, -1.079715e-06, -2.359874e-08),
    6: (63.47584, -3.276781e-08, -4.214695e-09, 3.071964e-10, 0.0),
}  # fmt: skip


def rows(d2, d5, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (-206.252692, 2.0, 1.49241),  # 1
        (11.246203, d2, None),
        (0.0, 1.631023, None),
        (-51.639923, 6.743478, 1.49241),
        (-6.438854, d5, None),  # 5
        (78410.607965, 0.0, 1001.0),
        (0.0, 1.5, 1.49241),
        (0.0, d8, None),  # 8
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
