"""Wide-angle lens, 5 elements, 0.982 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 7
EPD = 0.049  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-1.0661, 0.17594, -0.21299, 0.39976, -0.58386, 0.4278, -0.17345, 0.040246, -0.005034, 0.00026407),
    4: (-1.6301, 0.85295, -0.63563, 0.85861, -2.8702, 4.1012, -2.9438, 1.1485, -0.23269, 0.019068),
    5: (-10.174, 0.065055, -0.063591, 0.18574, -0.28795, 0.22571, -0.074133, -0.00531, 0.0092563, -0.0016142),
    6: (-4.3138, -0.012718, -0.0085906, 0.078832, -0.20409, 0.28369, -0.22561, 0.10441, -0.026492, 0.0028864),
    7: (-10.038, 0.32471, -0.082778, -4.8041, 37.103, -174.5, 560.64, -1170.5, 1430.5, -800.34),
    8: (-1.2002, 0.97354, 0.53566, -4.47, 19.444, -98.074, 310.89, -563.09, 531.52, -191.88),
    9: (-1.2002, 0.97354, 0.53566, -4.47, 19.444, -98.074, 310.89, -563.09, 531.52, -191.88),
    10: (-5.423, -0.036181, -0.95346, 5.1921, -19.812, 57.331, -112.11, 132.44, -83.004, 20.704),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.298, 0.798, 1.895),  # 1
    (2.2, 0.466, None),
    (1.019, 0.685, 1.5444),
    (0.619, 1.44, None),
    (-4.4, 0.743, 1.6613),  # 5
    (-1.451, 0.752, None),
    (3.1, 0.479, 1.6613),
    (1.167, 0.0, None),
    (1.167, 1.053, 1.5444),
    (-1.4, 1.293, None),  # 10
    (0.0, 0.21, 1.5233),
    (0.0, 0.119, None),  # 12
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
