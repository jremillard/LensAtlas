"""Camera lens, 10 elements, 34.3 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d19
    1: (7.12, 5.63, 39.0),
    2: (6.35, 5.68, 39.72),
    3: (5.75, 5.68, 40.32),
    4: (4.26, 5.44, 42.05),
    5: (2.36, 4.05, 45.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -1.24791e-06, -1.47222e-09, 1.06536e-12, -1.31255e-15),
    18: (0.0, -5.97888e-06, -3.8365e-11, -9.52349e-12, 1.07757e-14),
}  # fmt: skip


def rows(d6, d11, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (566.494, 2.59, 1.84666),  # 1
        (39.737, 6.58, None),
        (121.013, 3.52, 1.58313),
        (48.234, 12.5, None),
        (81.457, 7.64, 2.001),  # 5
        (-130.112, d6, None),
        (59.439, 3.79, 1.883),
        (363.856, 11.14, None),
        (227.235, 5.79, 1.804),
        (-34.813, 1.49, 1.738),  # 10
        (45.739, d11, None),
        (0.0, 6.15, None),
        (-21.393, 1.5, 1.78472),
        (149.913, 4.91, 1.72916),
        (-52.78, 1.04, None),  # 15
        (82.184, 7.53, 1.59522),
        (-36.228, 0.21, None),
        (-331.187, 4.09, 1.854),
        (-55.434, d19, None),  # 19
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
