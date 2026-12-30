"""Camera lens, 7 elements, f/1.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1573, 0.00060551, 0.030026, -0.11089, 0.22595, -0.26806, 0.15227, -0.0065149, -0.039346, 0.013378),
    2: (-25.3165, -0.052015, -0.071564, 0.38739, -0.99658, 1.6662, -1.846, 1.2664, -0.48169, 0.077113),
    3: (-26.7073, -0.11495, 0.032475, 0.17174, 0.11787, -1.1378, 2.156, -2.0803, 1.0824, -0.24113),
    4: (-1.2712, -0.028264, -0.1985, 1.8803, -8.5804, 26.411, -52.23, 63.462, -43.093, 12.619),
    5: (-98.9925, 0.030428, -0.41536, 1.9552, -9.4253, 29.91, -59.589, 72.047, -48.233, 13.78),
    6: (-99.0, 0.014904, -0.55515, 2.4919, -9.6007, 24.377, -39.502, 39.5, -22.203, 5.3444),
    7: (99.0, -0.1613, 0.047353, -2.0712, 10.179, -27.196, 43.871, -41.925, 21.379, -4.34),
    8: (6.0311, -0.10893, -0.23527, 0.33539, -0.39584, 1.0267, -2.0499, 2.2162, -1.3147, 0.36598),
    9: (-99.0, -0.085152, -0.16386, 0.45281, -1.1069, 2.3641, -3.2289, 2.5055, -1.0116, 0.16667),
    10: (99.0, -0.097417, -0.15208, 0.42939, -0.93997, 1.6612, -1.8806, 1.2458, -0.43945, 0.063755),
    11: (45.9948, 0.14509, -0.15861, 0.10665, -0.2031, 0.24658, -0.17022, 0.068455, -0.014809, 0.0013191),
    12: (-22.8255, 0.13331, 0.16545, -0.3825, 0.29365, -0.11728, 0.025184, -0.0025474, 4.5267e-05, 7.0686e-06),
    13: (99.0, -0.10207, 0.026699, 0.006483, 0.019414, -0.021403, 0.0084021, -0.0016344, 0.00015996, -6.3221e-06),
    14: (-6.6817, -0.090439, 0.045947, -0.021362, 0.0088635, -0.003054, 0.00075309, -0.00011683, 9.984e-06, -3.5534e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5157, 0.6697, 1.55),  # 1
    (5.711, 0.1101, None),
    (7.6206, 0.23, 1.67),
    (3.2957, 0.196, None),
    (10.8073, 0.242, 1.54),  # 5
    (-168.5487, 0.1462, None),
    (99.0, 0.18, 1.55),
    (-99.0, 0.2, None),
    (-99.0, 0.2261, 1.67),
    (102.5926, 0.383, None),  # 10
    (11.3136, 0.4502, 1.55),
    (-2.0281, 0.14, None),
    (38.586, 0.5023, 1.54),
    (1.1761, 0.2944, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.38, None),  # 16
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
