"""Miniature camera lens, 6 elements, 4.76 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 2.97489

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (-0.976655, -0.01192969, 0.03865475, -0.1195738, 0.1766653, -0.1576929, 0.07981613, -0.02101411, 0.002241676),
    3: (-19.35882, 0.01855313, -0.1117583, 0.1265626, -0.0962734, 0.05292456, -0.01761668, 0.002972028, -0.0001911757),
    4: (-11.2366, 0.006420155, -0.08335213, 0.149171, -0.1763402, 0.166129, -0.0959347, 0.02935732, -0.003724897),
    5: (0.0, -0.1310087, 0.2720859, -0.3180566, 0.214492, -0.1029006, 0.04324201, -0.01331421, 0.001804316),
    6: (0.0, -0.112578, 0.2994328, -0.3353825, 0.1909099, -0.07522507, 0.03914649, -0.01697107, 0.002943707),
    7: (0.9708958, -0.02887413, 0.1493992, -0.2873687, 0.4406111, -0.4926013, 0.3546457, -0.1407541, 0.02369863),
    8: (-0.5845881, -0.100857, 0.1122993, -0.3018365, 0.4373752, -0.3569546, 0.1514429, -0.02545006, 0.0),
    9: (-0.1723744, -0.09305235, 0.1140507, -0.2756126, 0.3332573, -0.225102, 0.07967676, -0.01118958, 0.0),
    10: (3.394546, -0.01430694, 0.09042992, -0.1148358, 0.05712912, -0.01409223, 0.001417493, 1.25743e-05, 0.0),
    11: (-5.484798, -0.01001347, 0.06967656, -0.1090545, 0.07076642, -0.02268863, 0.003561679, -0.0002199, 0.0),
    12: (0.0, 0.07466269, -0.07903925, -0.01380549, 0.03162618, -0.01289857, 0.002259601, -0.0001484958, 0.0),
    13: (0.0, 0.07868812, -0.1133632, 0.05093735, -0.01167611, 0.001354466, -6.231025e-05, 0.0, 0.0),
    14: (3.952089, -0.2149192, 0.09596561, -0.02306028, 0.003380942, -0.0003010188, 1.500206e-05, -3.237248e-07, 0.0),
    15: (-8.449574, -0.1114224, 0.05380307, -0.01558395, 0.002715695, -0.0002846377, 1.649876e-05, -4.0288e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.3802, None),  # 1
    (2.0, 0.5126, 1.544),
    (2.9904, 0.115, None),
    (2.8617, 0.6318, 1.544),
    (30.8696, 0.03, None),  # 5
    (18.5156, 0.22, 1.671),
    (4.3394, 0.4403, None),
    (4.8506, 0.2813, 1.671),
    (6.0814, 0.5173, None),
    (-6.175, 0.5065, 1.535),  # 10
    (-2.2018, 0.0314, None),
    (0.0, 0.4445, 1.671),
    (0.0, 0.1848, None),
    (8.2157, 0.4875, 1.535),
    (1.6007, 0.3, None),  # 15
    (0.0, 0.21, 1.517),
    (0.0, 0.6931, None),  # 17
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
lens = build(ROWS, angle=39.1)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
