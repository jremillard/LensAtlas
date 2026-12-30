"""Small zoom lens for an electronic camera, 2.75-5.5 mm, F/1.7-2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 4
EPD = 0.14  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (4.398, 0.468, 0.805822),
    2: (2.249, 2.797, 0.625972),
    3: (0.644, 3.998, 1.02967),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 0.0014639, 2.6163e-05, -4.8682e-07, -5.8626e-09, 7.8908e-11, 8.5932e-14),
    2: (0.0, 0.008535, 0.0015387, 9.7529e-05, -8.0871e-06, -1.8211e-06, 7.8755e-07),
    3: (0.0, 0.0019156, -0.0011891, -0.00089141, 0.00050152, -0.00011451, 9.008e-06),
    5: (0.0, -0.0056232, -0.002076, 0.00024941, 9.7952e-05, 5.5174e-06, -7.5037e-06),
    6: (0.0, -0.062186, 0.00024896, 0.0067076, -0.00052346, -0.00047997, 7.1999e-05),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 6: radius (0 is flat), thickness, index."""
    return [
        (13.3243, 4.3883, 1.49354),  # 1
        (2.511, d2, None),
        (5.3905, 4.12155, 1.48914),
        (-3.9133, d4, None),
        (3.0405, 3.81871, 1.48914),  # 5
        (3.4578, d6, None),  # 6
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
