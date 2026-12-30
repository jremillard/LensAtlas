"""Miniature camera lens, 5 elements, 4.54 mm, f/2.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

POSITIONS = {  # d3
    1: (0.19,),
    2: (0.278,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-6.38848, 0.229846, -0.179577, 0.27165, -0.197846, 0.0668855, 0.0217661),
    3: (-1.0, 0.054505, 0.072173, -0.218939, 0.420281, -0.0805981, -0.111609),
    4: (-20.797, 0.0393122, -0.0984031, 0.294058, -0.839057, 1.31077, -0.769226),
    5: (36.6321, 0.0421054, -0.0709929, 0.134132, -0.329086, 0.363578, -0.154035),
    6: (0.0, -0.0764127, -0.188312, 0.39823, -0.437268, 0.160962, 0.0),
    7: (0.0, -0.0789063, -0.108385, 0.12342, -0.0639774, 0.0187402, 0.0),
    8: (3.76848, 0.042979, 0.0343932, -0.211215, 0.312515, -0.169117, 0.0326241),
    9: (-4.08879, -0.105839, 0.131758, -0.114579, 0.0670933, -0.0175478, 0.00139828),
    10: (-25.6155, -0.0113495, -0.0293976, 0.0121378, -0.000798197, -0.000208022, 2.49826e-05),
    11: (-11.5474, -0.0428815, 0.0119212, -0.00578496, 0.00155903, -0.000208174, 1.10379e-05),
}  # fmt: skip


def rows(d3):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (0.0, -0.18, None),  # 1
        (1.569857, 0.603, 1.544),
        (22.936248, d3, None),
        (-8.520521, 0.73, 1.65),
        (6.537925, 0.43, None),  # 5
        (-13.992371, 0.272, 1.65),
        (-28.169268, 0.153, None),
        (-3.004038, 0.614, 1.544),
        (-1.189474, 0.51, None),
        (-4.650438, 0.593, 1.544),  # 10
        (2.358114, 0.6, None),
        (0.0, 0.3, 1.516),
        (0.0, 0.303, None),  # 13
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
