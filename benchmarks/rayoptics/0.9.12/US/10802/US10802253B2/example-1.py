"""Wide-angle lens, 6 elements, 2.67 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 1.21972

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-7.56921, 0.1908556, -0.1564168, 0.1043197, -0.04681788, 0.01262595, -0.001767654, 8.89725e-05),
    2: (0.0, 0.2367463, -0.2655881, 0.2498972, -0.1662623, 0.06922595, -0.01586973, 0.001504538),
    3: (0.0, -0.09570454, -0.2868712, 0.4316098, -0.8396602, 0.9470486, -0.4363544, 0.03376562),
    4: (0.0, -0.168074, -0.05126168, 0.6789455, -4.202887, 14.12197, -23.05579, 18.14219),
    6: (0.0, -0.02376226, 0.08790147, -0.7331799, 1.997164, -4.489499, 8.259229, -7.105242),
    7: (-0.4849741, -0.1647497, -0.02316727, -0.2691108, 1.426761, -3.949564, 4.836672, -2.044674),
    8: (0.0, -0.8536148, 2.233451, -6.766883, 18.57948, -28.86995, 23.02944, -7.36979),
    9: (-20.89906, -0.4113036, 0.71498, -3.248501, 7.474513, -7.919627, 4.023808, -0.8006114),
    10: (0.0, 1.132747, -2.653945, 3.793494, -3.491914, 2.161844, -0.8210451, 0.1400137),
    11: (0.0, -0.2270134, 1.275522, -2.027356, 1.659992, -0.7094939, 0.1441717, -0.009630467),
    12: (-15.88819, -0.03998492, -0.1089163, 0.1270213, -0.06818793, 0.02018252, -0.003149637, 0.0002015773),
    13: (-0.8126016, -0.2214474, 0.0946531, -0.03342639, 0.008368758, -0.001381228, 0.0001300845, -5.202592e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-4.2359, 0.3689, 1.639),  # 1
    (-4.9581, 0.1897, None),
    (1.1519, 0.3032, 1.661),
    (1.03, 0.3566, None),
    (0.0, 0.0736, None),  # 5
    (3.1743, 0.6012, 1.544),
    (-1.6683, 0.4407, None),
    (-1.2266, 0.3, 1.661),
    (-2.7533, 0.0228, None),
    (-1.4147, 0.4493, 1.535),  # 10
    (-1.5033, 0.0487, None),
    (1.3287, 0.9679, 1.614),
    (1.5009, 0.4, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.4425, None),  # 15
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
lens = build(ROWS, angle=50.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
