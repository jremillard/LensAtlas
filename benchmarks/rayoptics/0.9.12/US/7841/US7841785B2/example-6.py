"""Camera lens, 6 elements, 2.954 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0152, -0.00873, 0.107, -0.183, 0.694, -2.14, 8.57, 0.0, 0.0, 0.0),
    4: (27.2, 0.0343, -0.499, 1.14, -0.983, -11.5, -14.5, -216.0, 829.0, 0.0),
    5: (11.1, -0.182, -1.14, 2.31, -12.2, 3.69, 25.8, -3.77, -1620.0, -2050.0),
    8: (0.0, -0.0736, -0.0257, -0.0162, -0.0296, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-544.0, -0.109, -0.00261, -0.00862, -0.0158, -0.0189, -0.0165, -0.0102, 0.000672, 0.016),
    12: (-131.0, -0.139, 0.0293, -0.0237, -0.0176, 0.00883, 0.00573, -0.00387, 5.37e-05, 0.000147),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.758, 0.36, 1.5071),  # 1
    (0.0, 0.303, 1.8408),
    (0.0, 0.114, 1.61),
    (2.606, 0.281, None),
    (-1.751, 0.095, 1.61),  # 5
    (0.0, 0.36, 1.8408),
    (0.0, 0.198, 1.61),
    (-33.387, 0.11, None),
    (7.682, 0.11, 1.5305),
    (0.0, 0.312, 1.8408),  # 10
    (0.0, 0.51, 1.5305),
    (5.749, 0.528, None),
    (0.0, -0.002431, None),  # 13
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
