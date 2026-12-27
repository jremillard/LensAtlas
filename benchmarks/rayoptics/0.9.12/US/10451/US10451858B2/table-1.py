"""US10451858B2/table-1: zoom lens, 14 elements, 10.298 to 48.5 mm, f/3.6 to 5.79. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d12, d14, d23, d25
    1: (10.29845, 3.6, 39.76047, 1.8, 18.49692, 3.61695, 5.42688, 13.256088),
    2: (32.00216, 5.06, None, 16.93666, 5.54052, 3.90524, 19.42534, 13.256167),
    3: (48.49978, 5.79, None, 22.35926, 1.80069, 5.82908, 25.58847, 13.25626),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.30134e-05, 5.20059e-08, -1.38176e-09, 6.06866e-12),
    13: (-0.6678, 5.5597e-05, 3.96498e-07, 3.97804e-09, 0.0),
    14: (3.0, 9.44678e-05, 5.47705e-07, 1.37698e-23, 0.0),
    21: (-2.0412, 8.0784e-06, -1.60525e-07, -3.84486e-09, 0.0),
}  # fmt: skip


def rows(d5, d12, d14, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (132.7211, 1.6, (1.84666, 23.8)),  # 1
        (54.2419, 4.5271, (1.58913, 61.22)),
        (-1401.4921, 0.1, None),
        (36.9475, 4.0173, (1.6968, 55.52)),
        (200.3945, d5, None),  # 5
        (510.0, 0.08, (1.56093, 36.64)),
        (288.8364, 1.0, (1.816, 46.59)),
        (8.8676, 4.8531, None),
        (-23.6529, 0.9, (1.6968, 55.52)),
        (37.1909, 0.7644, None),  # 10
        (21.6553, 2.6218, (1.80809, 22.74)),
        (-149.6082, d12, None),
        (31.4469, 1.4931, (1.58913, 61.15)),
        (-454.8143, d14, None),
        (0.0, 1.7118, None),  # 15: stop
        (17.8093, 0.9, (1.834, 37.18)),
        (10.8731, 2.4554, (1.49782, 82.57)),
        (-36.974, 1.5005, None),
        (14.0517, 2.3992, (1.51823, 58.82)),
        (-15.0205, 1.0034, (1.85135, 40.13)),  # 20
        (-25.0875, 0.2985, None),
        (23.6629, 2.4328, (1.90265, 35.73)),
        (8.652, d23, None),
        (-29.8985, 2.0872, (1.61772, 49.81)),
        (-17.6129, d25, None),  # 25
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
