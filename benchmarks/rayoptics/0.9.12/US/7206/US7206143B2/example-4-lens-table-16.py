"""Miniature camera lens, 4 elements, 4.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.2823, -0.012738, 0.0068177, -0.010899, 0.0),
    4: (0.0, -0.0057451, 0.018548, -3.8413e-05, 0.0),
    6: (-1143.1884, 0.042933, -0.0095662, 0.00099442, 0.0),
    7: (-1.8506, 0.0023128, 0.0068882, -0.00012398, 0.0),
    8: (-3.7046, -0.0064475, -0.0026524, 0.00069705, -3.8784e-05),
    9: (-2.8662, -0.012113, 6.52e-05, 8.6272e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (3.2149, 1.0183, 1.52542),
    (-2.8101, 0.2, None),
    (-3.0754, 0.6, 1.58423),
    (4.1691, 0.38, None),  # 5
    (-12.9082, 1.029, 1.52542),
    (-2.8135, 0.3128, None),
    (1.6624, 0.8856, 1.52542),
    (1.4016, 1.5, None),
    (0.0, 0.5, 1.51633),  # 10
    (0.0, 0.2242, None),  # 11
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
