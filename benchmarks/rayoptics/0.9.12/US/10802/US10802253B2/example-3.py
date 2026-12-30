"""Wide-angle lens, 6 elements, 2.99 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.36614

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-9.99195, 0.2454532, -0.2659715, 0.2359187, -0.1415844, 0.05145611, -0.01012179, 0.0008071564),
    2: (0.0, 0.3029836, -0.5025882, 0.6800499, -0.6282706, 0.3519436, -0.1066821, 0.01334774),
    3: (0.0, -0.1858055, -0.1491647, -0.1011986, 0.8913356, -1.702356, 1.50598, -0.5086274),
    4: (0.0, -0.3282448, 0.4038303, -0.9749097, 0.5237332, 5.897148, -15.40615, 13.47634),
    6: (0.0, -0.03149952, -0.04169246, 0.03192162, -0.4459141, 0.881713, -0.7717792, 0.4645366),
    7: (-0.860095, -0.1672252, -0.09540866, 0.6463326, -2.507334, 5.080458, -5.362281, 2.353247),
    8: (0.0, -0.51426, 0.5989527, -0.140465, 1.655739, -3.043188, 2.109249, -0.5133556),
    9: (-18.64613, -0.1896724, -0.6304493, 1.046073, -0.4212104, 0.08726636, -0.1124756, 0.05399278),
    10: (0.0, 1.496952, -3.944496, 7.078588, -8.891211, 7.140681, -3.239592, 0.6332262),
    11: (0.0, 0.1237207, 0.3834365, -0.4024719, -0.2487491, 0.5497054, -0.2943441, 0.05423131),
    12: (-15.88821, -0.02710034, -0.3156474, 0.656147, -0.6819475, 0.3776031, -0.1070556, 0.01216009),
    13: (-1.788249, -0.2807268, 0.1996027, -0.1006005, 0.0320355, -0.006140247, 0.0006427443, -2.839846e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-4.372, 0.3917, 1.639),  # 1
    (-5.1973, 0.0339, None),
    (1.1605, 0.3073, 1.661),
    (1.0358, 0.4194, None),
    (0.0, 0.1437, None),  # 5
    (3.2153, 0.6312, 1.544),
    (-1.6899, 0.4741, None),
    (-1.1307, 0.3186, 1.661),
    (-1.9131, 0.0746, None),
    (-1.282, 0.4709, 1.535),  # 10
    (-1.4454, 0.02, None),
    (1.461, 0.8306, 1.614),
    (1.4206, 0.4, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.6646, None),  # 15
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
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


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=46.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
