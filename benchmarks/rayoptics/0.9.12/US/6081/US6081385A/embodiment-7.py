"""Zoom lens, 4 elements, 3.69 to 10.5 mm, f/4.1 to 5.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.18  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (8.563, 0.8, 3.391791),
    2: (4.194, 3.222, 3.39061),
    3: (0.82, 8.542, 3.39008),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.0024747949, 0.00010618463, -1.799684e-05, -1.7184476e-06, 2.3032385e-07),
    3: (0.0, -0.001224553, 0.00065385605, -0.00032422344, 7.1251604e-05, -4.897481e-06),
    4: (0.0, -0.003184353, 0.0029369237, -0.0022954183, 0.00076617927, -8.6999434e-05),
    8: (0.0, -0.0080434135, -0.0028840712, 0.0034107101, -0.002130469, 0.00046284236),
    9: (0.0, 0.00022954897, -0.0036331138, 0.0040459861, -0.001933306, 0.00034380873),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (46.083, 0.4, 1.6228),  # 1
        (2.883, 1.672, None),
        (5.884, 3.868, 1.84666),
        (7.604, d4, None),
        (0.0, 0.8, None),  # 5
        (2.913, 3.373, 1.48749),
        (-5.748, 0.293, None),
        (-3.92, 3.182, 1.84666),
        (-7.845, d9, None),
        (0.0, 4.2, 1.54426),  # 10
        (0.0, d11, None),  # 11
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
