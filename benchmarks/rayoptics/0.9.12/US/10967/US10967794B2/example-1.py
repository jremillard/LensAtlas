"""US10967794B2/example-1: zoom lens, 9 elements, 1.66 to 4.406 mm, f/4 to 6.24. RayOptics 0.9.12.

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
    1: (1.6603, 4.00183, None, 4.4335, 2.2844),
    2: (4.406, 6.24434, 36.861, 0.1004, 6.6175),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.4201e-03, 2.122e-04, -7.06042e-06, 1.81078e-08),
    4: (-0.00183138, -5.38722e-03, 6.69074e-04, -6.39084e-06, -2.00828e-06),
    10: (0.0, 5.64426e-03, -1.00646e-02, 2.26343e-02, -1.38613e-02),
    16: (-0.87892, 3.45772e-03, -8.57563e-04, -3.31787e-05, -3.6483e-06),
    17: (0.951784, 7.70165e-03, -1.6549e-03, -3.0358e-05, 1.67798e-10),
}  # fmt: skip


def rows(d6, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (11.848, 1.0, (2.001, 29.1)),  # 1
        (4.8438, 3.5375, None),
        (-24.4986, 0.7, (1.80998, 40.9)),
        (2.7725, 1.0299, None),
        (5.3323, 0.6124, (2.1042, 17)),  # 5
        (10.7142, d6, None),
        (6.988, 0.475, (1.84666, 23.8)),
        (-10.6171, 0.1, None),
        (0.0, 0.3651, None),  # 9: stop
        (4.4189, 1.4918, (1.68893, 31.1)),  # 10
        (-1.9703, 0.005, (1.56732, 42.8)),
        (-1.9703, 0.7, (2.00272, 19.3)),
        (5.0748, 0.5938, None),
        (6.097, 1.7624, (1.60311, 60.7)),
        (-5.0607, 0.1092, None),  # 15
        (4.9262, 1.0, (2.00272, 19.3)),
        (4.8544, d17, None),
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
