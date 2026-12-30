"""Wide-angle lens, 5 elements, 2.34 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (0.0, -0.011619, 0.0073113, -0.0049049, 0.00079842, -4.5532e-14, -1.0883e-15, -2.7234e-17),
    5: (0.0, -0.019859, -0.0046259, 0.001558, -0.00022089, 3.7275e-06, -1.0885e-15, -2.7236e-17),
    6: (0.0, -0.0089321, -0.00043339, -9.7024e-06, -3.9444e-05, -1.0257e-07, -2.6512e-07, -2.7215e-17),
    7: (0.0, -0.0029512, 9.8659e-06, -0.00017126, -3.4165e-05, 5.0359e-07, 9.2698e-08, -2.7307e-17),
    8: (0.0, 0.00062035, -0.0017352, -6.1179e-05, -2.0162e-05, 1.7676e-06, 9.1516e-08, -2.7386e-17),
    9: (0.0, 0.0066532, -0.00060848, -0.0001273, 2.0161e-05, -4.7935e-07, 4.1997e-08, -2.6684e-17),
    10: (0.0, -0.018662, 0.00097676, 0.00016342, -1.5844e-05, -8.1029e-07, 1.8927e-08, -3.6774e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.193, 1.0041, 1.53),  # 1
    (1.6409, 1.3855, None),
    (0.0, 0.0535, None),
    (6.2758, 2.1493, 1.53),
    (-6.8984, 0.05, None),  # 5
    (2.716, 0.4456, 1.53),
    (3.2743, 0.7709, None),
    (3.5257, 0.7454, 1.53),
    (-29.3362, 0.0728, None),
    (3.0028, 1.746, 1.62),  # 10
    (4.2436, 0.827, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5399, None),  # 13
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
