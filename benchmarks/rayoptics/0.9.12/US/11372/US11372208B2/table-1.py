"""Miniature camera lens, 5 elements, 5.49 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-9.1264, 0.4159, -0.61728, 0.96355, -0.98614, 0.58615, -0.145221433, 0.0),
    2: (-16.8, -0.012034, 0.027259, 0.028481, -0.10015, 0.12624, -0.068926453, 0.0),
    3: (-2.6946, 0.0084089, 0.18618, -0.18103, -0.030275, 0.14363, -0.094734793, 0.0),
    4: (-4.0913, 0.028567, 0.37633, -0.75548, 1.5246, -1.7883, 0.884106151, 0.0),
    5: (-0.0375, -0.17781, 0.19272, -0.098119, 0.23987, -0.28074, 0.097636216, 0.0),
    6: (-16.8, -0.15903, 0.22526, -0.25529, 0.41229, -0.31672, 0.083066222, 0.0),
    7: (-16.8, -0.20534, 0.029911, 0.00054869, 0.0086485, -0.0041934, 0.00056183, 0.0),
    8: (-6.7557, -0.12732, 0.034079, -0.005855, -0.00029483, 0.00046048, -0.000113079, 9.1232e-06),
    9: (-1.1752, -0.065236, 0.040104, -0.017119, 0.0040871, -0.00053463, 3.65912e-05, -1.0572e-06),
    10: (-6.0, -0.064868, 0.016621, 0.0024095, -0.0028267, 0.00072712, -8.17e-05, 3.51e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3871, 0.7019, 1.55),  # 1
    (9.6133, 0.2325, None),
    (-5.3665, 0.233, 1.64),
    (6.1189, 0.4177, None),
    (14.8887, 0.2592, 1.67),  # 5
    (230.679, 0.9207, None),
    (3.569, 0.331, 1.55),
    (1.866, 0.2825, None),
    (8.5103, 0.6096, 1.64),
    (12.5793, 0.4339, None),  # 10
    (0.0, 0.3, 1.52),
    (0.0, 0.59, None),  # 12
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
