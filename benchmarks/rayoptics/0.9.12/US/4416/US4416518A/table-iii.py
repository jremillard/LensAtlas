"""Zoom lens, 10 elements, 7.9 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.864111, -0.000101718, -1.33362e-07, -1.23607e-08, 1.19575e-10),
    8: (-0.0687745, 2.05245e-06, -4.29973e-08, 1.41858e-09, -1.73662e-11),
    10: (-5.06288, -7.45166e-05, -2.89507e-07, 1.75248e-09, -5.15778e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (115.145, 2.935, 1.723153),  # 1
    (46.191, 11.768, 1.622857),
    (-248.84, 0.05, None),
    (63.147, 5.243, 1.622857),
    (135.414, 2.507, None),  # 5
    (-19.756, 0.688, 1.591288),
    (11.786, 3.279, None),
    (237.568, 1.68, 1.584777),
    (-51.002, 59.431, None),
    (42.857, 2.329, 1.584777),  # 10
    (-31.066, 7.373, None),
    (550.809, 3.487, 1.622857),
    (-16.221, 0.04, None),
    (-401.781, 0.788, 1.812529),
    (13.928, 1.259, None),  # 15
    (42.759, 2.2, 1.622857),
    (-26.586, 0.05, None),
    (0.0, 26.5, 1.518727),
    (0.0, 4.25, None),  # 19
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
