"""Zoom lens, 10 elements, 1 to 20 mm, f/1.89 to 3.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d16, d19, d21
    1: (0.17, 7.07, 2.51, 1.22, 1.317221),
    2: (5.43, 1.81, 1.24, 2.5, 1.316835),
    3: (6.91, 0.33, 2.95, 0.78, 1.336703),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.170649, 6.917e-05, 0.000375749, -0.00112207, 0.00039987, 0.00035913),
    15: (-2.43481, -0.0130559, -0.00105458, -0.00416775, -0.0012287, 0.0),
    16: (0.253727, -0.00897451, -0.00143273, -0.00376794, -0.000923858, 2.32567e-06),
}  # fmt: skip


def rows(d5, d13, d16, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (13.233, 0.34, 1.84666),  # 1
        (7.17, 1.27, 1.603112),
        (-105.995, 0.05, None),
        (6.33, 0.68, 1.696797),
        (14.095, d5, None),  # 5
        (7.072, 0.2, 1.834807),
        (1.465, 0.8, None),
        (-30.695, 0.17, 1.834),
        (6.535, 0.07, None),
        (2.273, 0.68, 1.84666),  # 10
        (-20.04, 0.06, None),
        (-6.212, 0.17, 1.882997),
        (4.029, d13, None),
        (0.0, 0.24, None),
        (7.266, 0.42, 1.58913),  # 15
        (-6.822, d16, None),
        (3.832, 0.2, 1.805181),
        (1.708, 0.73, 1.622992),
        (-5.692, d19, None),
        (0.0, 0.8, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
