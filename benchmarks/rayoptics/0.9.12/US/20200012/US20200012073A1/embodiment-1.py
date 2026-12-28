"""US20200012073A1/embodiment-1: camera lens, 14 elements, 86.53 mm, f/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 86.53 / 1.24
HALF_FIELD = 14.04

ASPHERES = {  # surface: conic constant, A4, A6, A8
    8: (0.0, -2.2875e-06, -2.1286e-10, 2.6709e-13),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (71.655, 15.57, (1.618, 63.4)),  # 1
    (-149.456, 3.0, (1.72047, 34.7)),
    (112.469, 14.36, None),
    (67.332, 5.75, (1.92286, 20.9)),
    (141.236, 0.3, None),  # 5
    (39.868, 11.43, (1.497, 81.5)),
    (200.86, 6.51, None),
    (75.484, 2.5, (1.85478, 24.8)),
    (27.701, 10.68, None),
    (0.0, 4.51, None),  # 10: stop
    (-85.831, 1.5, (1.85478, 24.8)),
    (33.313, 9.5, (1.883, 40.8)),
    (-68.563, 2.28, None),
    (-48.43, 1.7, (1.54072, 47.2)),
    (58.169, 1.0, (1.60401, 20.8)),  # 15
    (77.751, 6.95, (1.95375, 32.3)),
    (-77.751, 1.64, None),
    (204.839, 7.0, (1.95375, 32.3)),
    (-48.06, 2.2, (1.62004, 36.3)),
    (97.164, 5.4, None),  # 20
    (-52.101, 1.65, (1.68893, 31.1)),
    (237.864, 0.15, None),
    (97.826, 4.0, (1.90043, 37.4)),
    (-370.202, 14.91, None),
]


def build(angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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


lens = build(HALF_FIELD)
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
