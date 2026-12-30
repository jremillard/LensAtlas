"""Camera lens, 7 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0658, -0.00776, 0.002451, -0.02496, 0.030874, -0.02234, 0.007254, -0.00111, 0.000159, -2.6e-05),
    2: (2.2903, 0.00546, -0.02778, -0.14475, 0.48689, -0.79651, 0.73033, -0.37707, 0.10284, -0.01157),
    3: (17.8062, 0.00152, -0.04355, -0.0325, 0.30441, -0.61437, 0.63225, -0.35838, 0.10676, -0.01309),
    4: (-11.5083, -0.03302, 0.02615, -0.15476, 0.64264, -1.3279, 1.5763, -1.0897, 0.40679, -0.06319),
    5: (-1.1057, -0.05053, -0.00419, 0.045308, -0.18785, 0.37403, -0.44317, 0.31409, -0.12291, 0.020656),
    6: (61.891, -0.0299, -0.04279, 0.070292, -0.20173, 0.35668, -0.39277, 0.26684, -0.10315, 0.017393),
    7: (5.2157, -0.01095, -0.33811, 1.0574, -1.8076, 2.0647, -1.4689, 0.57127, -0.09303, -3e-05),
    8: (8.8851, 0.035555, -0.47437, 1.2357, -1.8067, 1.8091, -1.1697, 0.44414, -0.0871, 0.006436),
    9: (-13.5545, 0.062099, -0.2417, 0.29867, -0.20539, 0.024229, 0.089325, -0.08109, 0.030427, -0.00443),
    10: (38.4079, 0.10064, -0.09352, 0.042414, -0.00859, -0.00156, 0.001274, -0.00026, 1.72e-05, 0.0),
    11: (1.1809, -0.05606, 0.11662, -0.21005, 0.21234, -0.12775, 0.047065, -0.01038, 0.001256, -6.4e-05),
    12: (-0.7146, -0.17881, 0.48305, -0.64967, 0.47243, -0.20583, 0.0557, -0.0092, 0.00085, -3.4e-05),
    13: (0.0473, -0.11088, 0.48083, -0.73168, 0.55857, -0.24609, 0.065687, -0.01051, 0.000928, -3.5e-05),
    14: (-99.0, 0.074725, -0.06355, -0.00183, 0.017444, -0.00828, 0.001917, -0.00025, 1.75e-05, -5.2e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8613, 0.5896, 1.55),  # 1
    (4.3099, 0.1, None),
    (12.6161, 0.19, 1.67),
    (4.1, 0.2188, None),
    (2.1506, 0.4773, 1.55),  # 5
    (10.6629, 0.5887, None),
    (-4.7485, 0.19, 1.65),
    (-6.7801, 0.203, None),
    (6.7924, 0.7024, 1.55),
    (-19.2185, 0.4429, None),  # 10
    (-4.8401, 0.3906, 1.65),
    (-5.7986, 0.1443, None),
    (-2.8386, 0.3216, 1.54),
    (7.6717, 0.4458, None),  # 14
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
