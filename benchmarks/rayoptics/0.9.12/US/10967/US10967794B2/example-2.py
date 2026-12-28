"""US10967794B2/example-2: zoom lens, 9 elements, 0.995 to 2.997 mm, f/2.06 to 3.66. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d15
    1: (0.9947, 2.06113, None, 6.2212, 0.6),
    2: (2.9974, 3.66045, 35.836, 0.3, 6.5212),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (500.0, -3.79945e-03, 2.91587e-04, -1.08682e-05, 1.637e-07),
    4: (-0.74538, -1.34302e-02, 3.56576e-04, 1.22068e-05, -2.64577e-06),
    7: (-1.28353, 6.42054e-03, 9.77481e-04, -7.63095e-05, 5.64541e-05),
    8: (0.0, 4.43274e-03, 1.03201e-03, 5.21289e-05, 9.29893e-05),
    14: (0.214915, 1.44982e-03, -6.08124e-04, 1.8192e-05, 9.93346e-07),
    15: (0.0, 1.39849e-02, -1.33576e-04, -7.23755e-06, -5.93264e-11),
    16: (0.0, -4.42218e-04, 2.53741e-04, -5.72403e-05, 4.81152e-07),
    17: (3.64412, 9.39007e-03, -6.03189e-04, -6.02825e-06, 1.64038e-07),
}  # fmt: skip


def rows(d6, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (16.7404, 1.0, (1.91082, 35.2)),  # 1
        (6.1937, 4.9766, None),
        (-117.5206, 1.0403, (1.80998, 40.9)),
        (2.0009, 1.3517, None),
        (6.7582, 1.1572, (2.1042, 17)),  # 5
        (32.8064, d6, None),
        (3.4056, 1.04, (1.83918, 23.9)),
        (6.9094, 0.5, None),
        (0.0, 0.2223, None),  # 9: stop
        (4.0337, 1.4324, (1.58913, 61.3)),  # 10
        (-2.5, 0.005, (1.56732, 42.8)),
        (-2.5, 0.9558, (1.94595, 18)),
        (14.3265, 1.1649, None),
        (3.3375, 1.282, (1.68893, 31.1)),
        (10.2032, d15, None),  # 15
        (6.8605, 1.388, (1.772, 50)),
        (-8.6246, 0.702, None),
        (0.0, 0.7, (1.5168, 64.2)),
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
