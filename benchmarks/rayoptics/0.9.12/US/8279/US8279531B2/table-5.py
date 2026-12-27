"""US8279531B2/table-5: zoom lens, 9 elements, 6.172 to 27.773 mm, f/3.42 to 6.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d7, d15, d17, d21
    1: (6.1719, 3.41944, 35.3519, 16.3236, 3.8, 4.154, 0.379927),
    2: (10.9699, 4.76199, None, 9.9741, 5.0398, 9.2637, 0.386339),
    3: (27.7733, 6.09949, None, 0.9, 14.8262, 8.5514, 0.339948),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -4.14435e-05, -1.42629e-06, 8.46111e-08, -1.65884e-09),
    9: (-0.537131, 1.10009e-04, -7.66573e-07, 1.26355e-07, -4.748e-10),
    14: (0.0, -9.53499e-04, -2.03088e-06, -5.12543e-07, 0.0),
    16: (0.0, 2.2412e-04, -2.16424e-05, 2.46375e-06, 0.0),
    18: (0.0, 3.24834e-04, 5.65419e-06, -4.96504e-08, 0.0),
    19: (0.0, 5.49934e-04, -3.71238e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (20.2987, 0.7, (1.8047, 41)),  # 1
        (9.1212, 2.3036, None),
        (0.0, 8.76, (1.84666, 23.8)),
        (0.0, 1.5558, None),
        (-9.8826, 0.4, (1.72916, 54.7)),  # 5
        (18.4415, 1.3294, (1.84666, 23.8)),
        (-61.6631, d7, None),
        (0.0, -0.2, None),  # 8: stop
        (8.056, 2.3945, (1.51443, 63.3)),
        (-55.4667, 0.3, None),  # 10
        (9.5276, 2.5556, (1.497, 81.6)),
        (-15.0627, 0.4, (1.8061, 33.3)),
        (14.7746, 0.5489, None),
        (18.217, 1.7942, (1.51443, 63.3)),
        (-13.2736, d15, None),  # 15
        (-24.9925, 0.7, (1.60602, 57.4)),
        (6.0244, d17, None),
        (12.1642, 2.7804, (1.60602, 57.4)),
        (-23.3869, 3.0, None),
        (0.0, 0.9, (1.5168, 64.2)),  # 20
        (0.0, d21, None),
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
