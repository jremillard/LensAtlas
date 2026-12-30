"""Camera lens with room for a converter, 29.2 mm f/3.6, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9
    1: (13.41373,),
    2: (16.4332,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.1269, 4.823e-06, -7.972e-06, 4.476e-07, -9.964e-09),
    9: (-0.00632, 4.925e-06, 6.883e-08, 1.205e-10, -4.261e-11),
}  # fmt: skip


def rows(d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (9.2903, 2.07, 1.734),  # 1
        (19.7036, 0.85, None),
        (-24.949, 0.8, 1.84666),
        (38.5, 1.54, None),
        (28.794, 1.69, 1.8045),  # 5
        (-24.031, 0.5, None),
        (0.0, 7.25, None),
        (-5.356, 0.8, 1.49154),
        (-8.271, d9, None),  # 9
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
