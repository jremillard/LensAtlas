"""Miniature camera lens, 3 elements, 5.026 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (25.8408, -0.0684156, -0.0621334, 0.010721, -0.0907655, 0.0135422, 0.117743, -0.168189),
    3: (1.33811, -0.0270276, -0.0135115, -0.009193, 0.0144867, -0.00170906, -0.00642628, 0.00230094),
    4: (-0.870591, 0.131839, -0.0489233, -0.0459445, 0.171757, -0.190481, 0.0995151, -0.0200899),
    5: (3.47582, 0.0177139, 0.0152622, 0.0102421, -0.00672504, -0.000221724, 0.000916884, -0.000173322),
    6: (-8.50891, -0.00672094, 0.000335327, 0.000267567, -6.40441e-05, 4.91179e-06, -7.78488e-08, -1.88608e-08),
    7: (-2.05058, -0.0178476, 0.00225532, -0.000522183, 5.74739e-05, -2.94368e-06, 1.43928e-07, -1.05904e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.35, None),  # 1
    (4.89911, 1.152, 1.60602),
    (-2.08542, 0.6618, None),
    (-0.95813, 1.0269, 1.58387),
    (-4.5325, 0.3363, None),  # 5
    (2.25852, 2.1588, 1.53116),
    (6.6461, 0.3, None),
    (0.0, 0.43, 1.51633),
    (0.0, 1.019991, None),  # 9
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
