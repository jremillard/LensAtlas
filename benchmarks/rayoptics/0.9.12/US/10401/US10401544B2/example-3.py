"""Camera lens, 11 elements, 36 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d16
    1: (4.6, 0.8),
    2: (7.33, 11.86),
    3: (5.9, 23.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, -3.48818e-06, 4.64092e-08, -5.55436e-10, 3.41931e-12, -8.48042e-15),
}  # fmt: skip


def rows(d7, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (39.433, 2.83, 1.72916),  # 1
        (281.196, 0.15, None),
        (18.518, 4.27, 1.497),
        (42.242, 0.17, None),
        (42.828, 1.18, 1.51742),  # 5
        (14.224, 5.52, None),
        (0.0, d7, None),
        (-18.831, 1.08, 1.72047),
        (21.511, 6.53, 1.804),
        (-23.161, 2.06, None),  # 10
        (-17.544, 1.28, 1.69895),
        (46.103, 1.27, 1.63429),
        (-3465.813, 3.56, 1.83481),
        (-26.089, 0.15, None),
        (131.72, 2.63, 1.804),  # 15
        (-55.435, d16, None),
        (35.765, 4.64, 1.58313),
        (-56.187, 2.11, None),
        (-42.552, 1.15, 1.56732),
        (34.975, 17.38, None),  # 20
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
