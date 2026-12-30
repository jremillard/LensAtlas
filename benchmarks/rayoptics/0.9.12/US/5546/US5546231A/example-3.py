"""Zoom lens, 10 elements, 4.63 to 44.11 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d11, d13, d17, d19
    1: (1.0, 18.6, 5.88, 7.97, 1.023351),
    2: (10.48, 9.12, 2.99, 10.86, 1.003273),
    3: (16.3, 3.3, 5.41, 8.44, 0.9940585),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.1468, -4.8735e-05, 2.0382e-05, -1.0901e-06, 0.0),
    11: (0.0031183, -0.00013061, -1.7009e-06, -6.3024e-07, 3.1802e-08),
    12: (-2.6485, 7.5679e-05, -2.9367e-07, -8.0807e-08, 1.3842e-09),
    14: (-0.22627, -0.0001397, -5.6784e-07, 1.1746e-07, -1.7301e-09),
    17: (-0.059759, 0.00010373, 1.6624e-06, 2.46e-08, -7.8601e-10),
}  # fmt: skip


def rows(d6, d11, d13, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (38.842, 0.8, 1.84666),  # 1
        (19.541, 0.2, None),
        (19.58, 6.1, 1.5254),
        (-57.277, 0.2, None),
        (16.078, 3.25, 1.5254),  # 5
        (46.244, d6, None),
        (-55.154, 0.55, 1.72916),
        (5.08, 2.45, None),
        (-10.188, 1.2, 1.5254),
        (7.225, 2.4, 1.583),  # 10
        (-33.79, d11, None),
        (16.373, 2.8, 1.492),
        (-59.378, d13, None),
        (15.962, 4.5, 1.5254),
        (-9.973, 1.3, 1.583),  # 15
        (10.873, 4.3, 1.5254),
        (-11.894, d17, None),
        (0.0, 4.9, 1.51633),
        (0.0, d19, None),  # 19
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
