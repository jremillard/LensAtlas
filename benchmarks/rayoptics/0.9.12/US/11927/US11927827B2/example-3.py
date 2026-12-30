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
EPD = 3.37536

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.1939492, 0.002353183, 0.002340319, -0.00872423, 0.01623872, -0.01710201, 0.01066761, -0.003923671, 0.0007879335, -6.748734e-05),
    3: (0.01274648, -0.06584608, 0.1659053, -0.2227372, 0.1880707, -0.09821835, 0.02851998, -0.003039126, -0.000427861, 0.0001023035),
    4: (-0.3118118, -0.1193395, 0.1349921, 0.06236344, -0.4676992, 0.8029525, -0.73867, 0.3892009, -0.1108515, 0.01331426),
    5: (-1.333085, -0.06439769, 0.09683063, 0.1430563, -0.6550521, 1.44821, -1.856286, 1.460682, -0.6688877, 0.1389305),
    6: (-7.654769, 0.09067543, -0.2716232, 1.588394, -5.183845, 10.48739, -13.29768, 10.27345, -4.422068, 0.8132758),
    7: (9.878465, 0.1433454, -0.2059356, 1.00382, -2.73136, 4.581497, -4.822704, 3.084806, -1.090528, 0.1655328),
    8: (-9.998771, -0.06750083, 0.05726445, -0.06202304, 0.05507161, -0.03222748, 0.01176153, -0.002567769, 0.0003057146, -1.520615e-05),
    9: (0.2040763, -0.05421218, -0.01957552, 0.02936542, -0.01255083, 0.001535609, 0.0004353171, -0.0001655543, 1.929158e-05, -7.422102e-07),
    10: (7.907961, 0.02286156, -0.0780044, 0.06444665, -0.02659991, 0.005404292, -0.0002748792, -8.964975e-05, 1.642503e-05, -8.447654e-07),
    11: (0.6357514, 0.01044889, -0.03165255, 0.02168179, -0.007559197, 0.001461337, -0.0001509269, 7.112294e-06, -7.468412e-08, -5.833524e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.8458, None),  # 1
    (1.9055, 1.2185, 1.535),
    (127.7809, 0.079, None),
    (2.6626, 0.3, 1.671),
    (1.8364, 0.5227, None),  # 5
    (-3.3732, 0.4922, 1.614),
    (-21.784, 2.074, None),
    (-16.16, 0.34, 1.535),
    (5.263, 0.2715, None),
    (-38.3493, 0.8807, 1.671),  # 10
    (-4.2914, 0.4272, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.3838, None),  # 13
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
