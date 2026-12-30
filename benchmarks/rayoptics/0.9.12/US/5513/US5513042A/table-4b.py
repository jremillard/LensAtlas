"""Camera lens with an inserted wide-angle converter, 24.7 mm f/8.2, f/8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14
    1: (11.78462,),
    2: (13.85936,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (7982.0, 0.0005551, -0.0003602, 6.661e-05, -4.622e-06),
    13: (-0.1269, 4.823e-06, -7.972e-06, 4.476e-07, -9.964e-09),
    14: (-0.00632, 4.925e-06, 6.883e-08, 1.205e-10, -4.261e-11),
}  # fmt: skip


def rows(d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (9.2903, 2.07, 1.734),  # 1
        (19.7036, 0.85, None),
        (-24.949, 0.8, 1.84666),
        (38.5, 1.54, None),
        (28.794, 1.69, 1.8045),  # 5
        (-24.031, 0.5, None),
        (0.0, 0.5, None),
        (0.0, 0.61, None),
        (-25.561, 1.21, 1.883),
        (-8.3613, 0.1, None),  # 10
        (-9.8506, 0.8, 1.585),
        (239.975, 4.03, None),
        (-5.356, 0.8, 1.49154),
        (-8.271, d14, None),  # 14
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
print(json.dumps(out))
