"""Wide-angle lens, 5 elements, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.099  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-9.7891, 0.0039878, -0.00022125, 9.1487e-06, -2.4679e-07, 4.1969e-09, -3.947e-11, 1.5242e-13),
    2: (-21.21, 0.0091988, -0.0012003, 0.00010237, -5.37e-06, 1.6807e-07, -2.9078e-09, 2.1521e-11),
    3: (1.1923, 0.0054197, -0.0094525, 0.0039457, -0.001065, 0.00015893, -1.3346e-05, 4.678e-07),
    4: (-0.1651, -0.048952, 0.073165, -0.070543, 0.051403, -0.02097, 0.0048084, -0.00045752),
    5: (-3.9023, 0.004086, -0.0054065, 0.0022594, -0.00063322, 0.00010293, -9.0134e-06, 3.0913e-07),
    6: (2.6267, -0.020377, 0.00096595, 0.00099352, -0.00069453, 0.0002011, -2.6801e-05, 1.4101e-06),
    7: (-3.4794, -0.0032453, 0.0026154, -0.00075611, 9.8857e-05, -1.0732e-05, 3.4432e-07, -5.9364e-09),
    8: (-12.014, -0.011613, 0.0069425, -0.0016759, 0.00014598, -7.3967e-06, 3.3301e-07, -4.6936e-09),
    9: (-1.8745, -0.040872, 0.0011774, -0.00045816, 0.00013441, -1.4359e-05, 5.7535e-07, -9.2178e-09),
    10: (-3.5188, -0.0051639, -0.0067735, 0.0015011, -0.00018255, 1.265e-05, -4.8401e-07, 7.5549e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.4658, 2.3442, 1.53),  # 1
    (-3.3541, 0.3797, None),
    (3.8379, 0.5462, 1.62),
    (1.7122, 1.6195, None),
    (11.4503, 1.3724, 1.53),  # 5
    (-4.3354, 0.03, None),
    (3.187, 1.9324, 1.53),
    (-5.353, 0.4478, None),
    (2.6936, 1.0386, 1.62),
    (2.1958, 0.7756, None),  # 10
    (0.0, 0.21, 1.51),
    (0.0, 0.0549, None),  # 12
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
