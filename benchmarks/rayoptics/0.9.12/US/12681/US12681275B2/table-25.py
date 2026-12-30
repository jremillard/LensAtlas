"""Wide-angle lens, 6 elements, 2.916 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-2.35879, 0.012933, -0.010848, 0.0055562, -0.001403, 0.00013415, 3.3136e-05, -1.4755e-05, 2.236e-06, -1.272e-07),
    4: (-80.6776, 0.043303, -0.084961, 0.09119, -0.064035, 0.031156, -0.010233, 0.0021599, -0.00026514, 1.4377e-05),
    5: (-2.60254, 0.05238, -0.082474, 0.093102, -0.071606, 0.03814, -0.013627, 0.0031063, -0.00040818, 2.3539e-05),
    6: (-18.1446, 0.012994, -0.0033455, 0.0040021, -0.0048311, 0.0044718, -0.0026124, 0.00092737, -0.00018356, 1.5687e-05),
    7: (-5.3551, 0.018326, -0.003642, -0.0031699, 0.0057109, -0.0054156, 0.0025236, -0.00057391, 3.4294e-05, 4.8058e-06),
    8: (-4.59334, -0.12363, 0.17795, -0.17947, 0.12055, -0.054566, 0.016129, -0.0029321, 0.00029014, -1.1429e-05),
    9: (0.131495, -0.1614, 0.2313, -0.22431, 0.15612, -0.075069, 0.024239, -0.0049862, 0.00058897, -3.0359e-05),
    10: (90.0139, -0.075255, 0.070839, -0.048689, 0.026992, -0.010577, 0.0028112, -0.00048027, 4.7577e-05, -2.0753e-06),
    11: (-0.951169, -0.014724, 0.0028462, -0.00090456, 0.00020591, -3.029e-05, 2.8248e-06, -1.6129e-07, 5.1538e-09, -7.0225e-11),
    12: (5.67151, -0.017576, 0.00361, -0.0011265, 0.00023505, -3.0374e-05, 2.4359e-06, -1.1863e-07, 3.2102e-09, -3.6669e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.544, 0.635, 1.6936),  # 1
    (2.526, 2.579, None),
    (-2.077, 0.759, 1.5444),
    (-6.564, 0.097, None),
    (5.157, 1.03, 1.8017),  # 5
    (-7.232, 1.322, None),
    (6.062, 1.854, 1.5444),
    (-2.286, 0.121, None),
    (-3.301, 0.654, 1.67),
    (33.434, 2.823, None),  # 10
    (4.521, 1.811, 1.5444),
    (10.721, 0.243, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.532, None),  # 14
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
