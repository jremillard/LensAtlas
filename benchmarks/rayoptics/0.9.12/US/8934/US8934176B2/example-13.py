"""US8934176B2/example-13: zoom lens, 11 elements, 10.3 to 29.1 mm, f/3.64 to 5.86. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d8, d21
    1: (10.3, 3.64, 39.41, 23.8288, 18.439041),
    2: (18.75, 4.57, None, 7.904, 27.800732),
    3: (29.1, 5.86, None, 1.0, 39.266267),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.3105, 2.9268e-06, 5.0186e-08, 2.072e-09, -2.1936e-11),
    16: (10.0, 1.1167e-05, 1.2804e-06, -9.7386e-08, 2.7299e-09),
    21: (2.1942, 1.5565e-04, 1.5752e-06, 1.961e-08, 9.0671e-11),
}  # fmt: skip


def rows(d8, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (21.59, 1.8, (1.77377, 47.17)),  # 1
        (8.3834, 5.81, None),
        (-330.2204, 0.8, (1.755, 52.32)),
        (20.4287, 0.9, None),
        (34.6426, 1.58, (1.69895, 30.13)),  # 5
        (56.8065, 0.2, None),
        (17.3398, 2.42, (1.80518, 25.42)),
        (40.5926, d8, None),
        (38.9358, 0.8, (1.84666, 23.78)),
        (20.3696, 2.02, (1.64, 60.08)),  # 10
        (-52.1553, 3.41, None),
        (0.0, 0.4, None),  # 12: stop
        (8.7558, 2.14, (1.603, 65.44)),
        (11.3294, 2.22, None),
        (25.7295, 1.53, (1.77377, 47.17)),  # 15
        (836.1941, 1.7, None),
        (-63.5509, 1.9, (1.497, 81.54)),
        (-10.3135, 0.8, (1.83481, 42.71)),
        (12.9668, 0.5, None),
        (13.3652, 2.59, (1.6691, 55.42)),  # 20
        (-20.7258, d21, None),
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
