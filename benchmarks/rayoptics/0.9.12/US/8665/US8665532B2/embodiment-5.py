"""US8665532B2/embodiment-5: zoom lens, 11 elements, 5.173 to 38.992 mm, f/3.37 to 6.13. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d17, d19, d21
    1: (5.1735, 3.36744, 39.6852, 0.3, 13.8831, 5.5291, 2.5988, 0.594629),
    2: (14.214, 4.49445, None, 7.1102, 4.5255, 8.087, 5.5639, 0.571636),
    3: (38.9916, 6.13224, None, 14.5074, 0.3909, 16.8559, 3.6714, 0.536145),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 1.7078e-04, -1.75666e-06, -3.38736e-09, 0.0, 0.0),
    6: (0.0, 1.17656e-04, -6.52089e-06, 2.4815e-06, -1.34835e-07, 3.01206e-09),
    12: (0.0, -3.16945e-04, -7.49065e-06, 4.47061e-06, -3.13132e-07, 0.0),
    13: (0.0, 5.47088e-04, 6.18643e-06, 2.37386e-06, -9.42368e-08, 0.0),
    18: (0.0, -3.91662e-04, 2.92529e-05, -1.7621e-06, 5.43748e-08, -1.45926e-09),
    19: (0.0, -2.94164e-04, 1.58489e-05, -4.20391e-07, -2.0648e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (17.3005, 0.5, (2.00272, 19.3)),  # 1
        (11.7297, 0.01, (1.56732, 42.8)),
        (11.7297, 3.142, (1.72342, 38)),
        (160.6645, d4, None),
        (167.243, 0.3, (1.8047, 41)),  # 5
        (5.5292, 2.8001, None),
        (-13.2031, 0.4, (1.788, 47.5)),
        (3719.235, 0.1858, None),
        (15.7625, 0.9389, (1.94595, 18)),
        (241.0226, d10, None),  # 10
        (0.0, 0.625, None),  # 11: stop
        (6.0442, 2.4289, (1.52996, 55.8)),
        (-12.2088, 0.15, None),
        (5.0067, 1.7313, (1.6968, 55.5)),
        (-18.1983, 0.01, (1.56732, 42.8)),  # 15
        (-18.1983, 0.3, (1.90366, 31.3)),
        (3.7865, d17, None),
        (8.986, 1.654, (1.51845, 70)),
        (37.4896, d19, None),
        (0.0, 0.78, (1.5168, 64.2)),  # 20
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
