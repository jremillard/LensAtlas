"""Zoom lens, 8 elements, 25.8 to 48.7 mm, f/3.9 to 7.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (9.5, 8.903668),
    2: (1.967, 39.086796),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 1.7374444e-05, 1.2436375e-07, 1.0596746e-09),
    9: (0.0, 6.5104624e-05, 6.0185736e-07, -6.2908577e-09),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (876.511, 1.6, 1.6935),  # 1
        (10.223, 3.248, None),
        (17.37, 5.0, 1.66998),
        (-601.805, 4.462, None),
        (23.359, 3.738, 1.48749),  # 5
        (-9.076, 1.4, 1.84666),
        (-13.008, 2.295, None),
        (-17.208, 1.4, 1.58913),
        (-13.818, d9, None),
        (-19.603, 2.521, 1.80518),  # 10
        (-13.686, 3.508, None),
        (-11.315, 1.35, 1.834),
        (-19.287, 1.078, None),
        (-15.881, 1.4, 1.834),
        (-48.825, d15, None),  # 15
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
print(json.dumps(out))
