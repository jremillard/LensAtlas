"""Miniature camera lens, 4 elements, 4.235 mm, f/2.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.93338

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.2834, 0.0042598, 0.008039, 0.0056871, -0.057764, 0.13728, -0.13709, 0.053122),
    3: (0.986, -0.0037293, 0.080358, -0.38353, 1.0679, -1.599, 1.2262, -0.35924),
    4: (0.4442, 0.015146, -0.045397, 0.34813, -0.30285, -0.12592, 0.63794, -0.089105),
    5: (-0.9566, -0.029946, 0.046317, -0.29061, 0.60316, 0.10664, -1.5035, 1.1364),
    6: (-1.4837, -0.47103, -0.42993, 0.8679, -3.81, 5.7919, -5.6836, 1.9258),
    7: (-15.6568, -0.3057, 0.11354, -0.31033, 0.74215, -0.65304, 0.48934, -0.16184),
    8: (-86.2082, -0.3267, 0.33255, -0.26684, 0.060235, 0.054947, -0.033164, 0.0051649),
    9: (-58.6017, -0.31214, 0.32685, -0.31111, 0.1868, -0.070249, 0.014816, -0.0013134),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.2437, 0.4367, 1.537),  # 1
    (0.0, 0.1518, 1.537),  # 2: stop
    (2.9347, 0.4656, None),
    (1.96, 0.3478, 1.537),
    (2.1089, 0.4092, None),  # 5
    (-7.2764, 0.23, 1.622),
    (20.0673, 0.844, None),
    (-6.7138, 0.3473, 1.622),
    (7.8582, 0.1369, None),
    (0.0, 0.21, 1.517),  # 10
    (0.0, 0.4008, None),  # 11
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
lens = build(ROWS, angle=23.929)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
