"""Zoom lens, 5 elements, 4.6 to 8.7 mm, f/3.9 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13
    1: (3.926, 1.0, 2.29, 0.5233445),
    2: (0.5, 5.239, 1.477, 0.501426),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.00401, -0.000563, 2.09e-05, -8.22e-07, 1.32e-07),
    2: (0.0, 0.00619, 0.000348, -0.000383, 2.39e-05, 0.0),
    3: (0.0, 0.00219, -0.00114, -0.000149, 0.000111, -1.28e-05),
    4: (0.0, -0.000581, -0.0019, 0.000332, 5.21e-05, -1.02e-05),
    6: (0.0, -0.00778, -0.00328, 0.000414, -0.00118, 0.0),
    7: (0.0, 0.0236, -0.0159, 0.00112, -0.000108, 0.0),
    8: (0.0, -0.0226, -0.00647, -0.00416, 0.00122, 0.0),
    9: (0.0, -0.0404, 0.0116, -0.00467, 0.000595, 0.0),
    10: (0.0, 0.000651, -0.000299, 3.24e-05, -1.33e-06, 0.0),
    11: (0.0, 0.0027, -0.000594, 5.17e-05, -1.82e-06, 0.0),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-11.329, 0.8, 1.53048),  # 1
        (5.233, 0.726, None),
        (20.274, 0.8, 1.5834),
        (-33.382, d4, None),
        (0.0, 0.2, None),  # 5
        (2.465, 1.771, 1.53048),
        (-2.541, 0.2, None),
        (-7.837, 0.893, 1.5834),
        (1.975, d9, None),
        (36.047, 1.594, 1.53048),  # 10
        (-5.738, d11, None),
        (0.0, 0.3, 1.5168),
        (0.0, d13, None),  # 13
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
print(json.dumps(out))
