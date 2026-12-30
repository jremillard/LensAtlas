"""Miniature camera lens, 5 elements, 8.11 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.3763

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.1890607, 0.003298116, -0.001958502, 0.0006713723, 0.004012442, -0.007575741, 0.006207611, -0.002705575, 0.0006132612, -5.768452e-05),
    3: (0.01448191, -0.04157275, 0.05463318, 0.005571191, -0.08821529, 0.1164033, -0.07978158, 0.03131366, -0.006653051, 0.0005938009),
    4: (-0.3859441, -0.05926374, -0.1643789, 0.802097, -1.62384, 2.014289, -1.586895, 0.7693791, -0.2093885, 0.02452765),
    5: (-1.162909, 0.005243479, -0.3973808, 2.066551, -5.517752, 9.642688, -10.90871, 7.737691, -3.141232, 0.5595529),
    6: (-9.733415, 0.08560153, -0.195516, 1.118916, -3.539385, 7.09192, -9.005962, 7.011202, -3.051727, 0.5687071),
    7: (9.88033, 0.122787, -0.001824094, -0.07566622, 0.6687344, -2.030951, 3.212287, -2.851026, 1.341106, -0.2560279),
    8: (-9.998139, -0.08816667, 0.1321126, -0.140839, 0.09673623, -0.04263617, 0.01205241, -0.002119034, 0.0002111367, -9.088146e-06),
    9: (2.382937, -0.09302316, 0.04445999, -0.009394744, -0.005473187, 0.004645052, -0.001498614, 0.0002553662, -2.327866e-05, 9.320959e-07),
    10: (7.90852, 0.008243553, -0.08821769, 0.1005857, -0.06037781, 0.02174843, -0.004824577, 0.0006433354, -4.71433e-05, 1.455259e-06),
    11: (0.3993866, 0.00988891, -0.03244649, 0.0224654, -0.007903449, 0.001543717, -0.0001610545, 7.658624e-06, -8.141571e-08, -8.070502e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.8062, None),  # 1
    (1.9251, 1.2018, 1.535),
    (143.3499, 0.0824, None),
    (2.5823, 0.3179, 1.671),
    (1.7637, 0.5456, None),  # 5
    (-3.57, 0.4977, 1.614),
    (-23.7354, 2.1147, None),
    (-8.8984, 0.3405, 1.535),
    (5.9717, 0.198, None),
    (-176.9727, 0.8796, 1.671),  # 10
    (-4.2544, 0.71, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.1014, None),  # 13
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
lens = build(ROWS, angle=17.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
