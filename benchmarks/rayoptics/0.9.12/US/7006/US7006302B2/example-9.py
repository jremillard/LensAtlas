"""US7006302B2/example-9: zoom lens, 8 elements, 39.32 to 149.582 mm, f/6 to 13. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d12, d16
    1: (39.32, 6.0, 28.11, 4.38, 10.19, 8.39),
    2: (75.541, 9.0, 15.65, 12.58, 5.13, 23.17),
    3: (149.582, 13.0, 8.11, 17.59, 1.5, 52.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.16096e-04, 4.3989e-06, 0.0, 0.0),
    12: (0.0, -5.32787e-06, 4.60212e-06, -1.77226e-07, 5.08633e-09),
    13: (0.0, -9.17149e-05, -1.89922e-06, 4.63745e-08, -3.42772e-10),
    14: (0.0, -2.22227e-04, -3.89612e-06, 5.86071e-08, -4.01718e-10),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-22.189, 1.21, (1.84666, 23.78)),  # 1
        (-28.872, 0.2, None),
        (19.699, 3.46, (1.497, 81.54)),
        (-162.696, d4, None),
        (0.0, 1.13, None),  # 5: stop
        (-40.586, 1.03, (1.84666, 23.78)),
        (404.938, 0.87, None),
        (24.288, 3.48, (1.61293, 37)),
        (-5.886, 1.05, (1.788, 47.37)),
        (19.197, 0.34, None),  # 10
        (19.093, 4.03, (1.58313, 59.38)),
        (-9.247, d12, None),
        (-55.427, 3.31, (1.52542, 55.78)),
        (-88.668, 1.98, None),
        (-10.996, 1.5, (1.741, 52.64)),  # 15
        (174.539, d16, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
