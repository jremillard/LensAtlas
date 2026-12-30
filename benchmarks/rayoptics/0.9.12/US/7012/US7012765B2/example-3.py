"""Camera lens, 4 elements, 4.62 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (77.4968, -0.0543603, -0.0103748, -0.0395053, 0.0, 0.0),
    2: (0.151227, 0.0114048, 9.90814e-05, 0.00132594, 0.0, 0.0),
    3: (-0.602209, 0.0567399, 0.00607239, 0.00595071, 0.0, 0.0),
    6: (-3.28843, -0.0494607, 0.0189462, -0.00461869, 0.00073429, -5.24586e-05),
    7: (-4.50902, -0.0296054, 0.00499689, -0.00104125, 0.000125386, -1.19113e-05),
    8: (-5.75256, -0.0227327, 0.00233017, -0.000135574, -1.68679e-05, 1.56179e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.249, 1.4, 1.525),  # 1
    (-1.533, 0.56, None),
    (-1.071, 0.7, 1.583),
    (-8.63, 0.18, None),
    (-8.63, 1.4, 1.525),  # 5
    (-1.475, 0.15, None),
    (2.999, 0.75, 1.583),
    (1.747, 1.03, None),
    (0.0, 0.47, 1.5488),
    (0.0, 0.2, None),  # 10
    (0.0, 0.3, 1.51633),
    (0.0, 0.6954323, None),  # 12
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
