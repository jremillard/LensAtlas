"""US10967794B2/example-3: zoom lens, 10 elements, 1.777 to 4.409 mm, f/3.5 to 5.21. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d17
    1: (1.7766, 3.50302, None, 3.6539, 1.8478),
    2: (4.4094, 5.21491, 36.824, 0.3, 5.2017),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.46699e-03, 3.04731e-04, -1.43458e-05, 1.21014e-07),
    4: (0.0, -2.87134e-03, 3.1755e-04, -3.77317e-07, -1.99125e-06),
    10: (0.0, -8.28749e-03, 1.02678e-02, -1.66571e-02, 8.9618e-03),
    18: (0.0, -1.27485e-02, 1.01248e-04, -9.31178e-07, -1.81223e-09),
    19: (0.0, -8.0308e-03, 3.49428e-04, 3.0515e-10, 5.41456e-13),
}  # fmt: skip


def rows(d6, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (11.248, 0.5, (2.001, 29.1)),  # 1
        (3.7473, 2.8071, None),
        (-33.536, 0.5, (1.80998, 40.9)),
        (2.9079, 0.2295, None),
        (3.2508, 0.5, (2.1042, 17)),  # 5
        (5.3225, d6, None),
        (3.9016, 0.5672, (1.84666, 23.9)),
        (86.5163, 0.2677, None),
        (0.0, 0.2677, None),  # 9: stop
        (6.1772, 0.8613, (1.68893, 31.1)),  # 10
        (-3.0071, 0.006, (1.56732, 42.8)),
        (-3.0071, 0.3, (2.00272, 19.3)),
        (5.6997, 0.3, None),
        (21.0968, 0.8379, (1.63854, 55.4)),
        (-3.1892, 0.3, None),  # 15
        (4.8967, 0.5333, (1.883, 40.8)),
        (7.4222, d17, None),
        (-5.7895, 1.0, (1.82115, 24.1)),
        (-10.2585, 0.9206, None),
        (0.0, 0.7, (1.5168, 64.2)),  # 20
        (0.0, 0.1, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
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


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
