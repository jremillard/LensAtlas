"""US9823452B2/example-7: zoom lens, 9 elements, 14.39 to 41.42 mm, f/3.6 to 5.6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d8, d14, d18
    1: (14.39, 3.6, 40.465, 6.52, 13.45, 5.77, 7.0),
    2: (24.24, 4.5, None, 7.89, 5.21, 5.21, 16.52),
    3: (41.42, 5.6, None, 5.11, 1.0, 4.63, 31.67),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -7.678e-05, 0.0, 0.0),
    4: (0.0, -1.21024e-04, -2.4845e-08, 0.0),
    9: (0.0, -4.84811e-05, -6.49137e-08, -1.58708e-09),
    10: (0.225, 4.80665e-05, -4.37945e-08, -1.2142e-10),
    17: (0.0, -8.15639e-05, 5.45068e-07, 5.5564e-08),
    18: (0.0, -1.02625e-04, 1.20719e-06, -1.58771e-09),
}  # fmt: skip


def rows(d6, d8, d14, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (36.778, 1.8, (1.741, 52.64)),  # 1
        (12.786, 6.9, None),
        (267.178, 1.5, (1.59201, 67.02)),
        (54.001, 1.09, None),
        (66.351, 2.3, (1.92286, 20.88)),  # 5
        (-139.338, d6, None),
        (-16.3, 1.2, (1.883, 40.76)),
        (-30.432, d8, None),
        (11.205, 4.3, (1.55332, 71.68)),
        (-28.851, 1.51, None),  # 10
        (0.0, 1.76, None),  # 11: stop
        (34.337, 2.58, (1.497, 81.54)),
        (-10.674, 1.53, (1.90366, 31.32)),
        (-246.597, d14, None),
        (-73.126, 3.0, (1.84666, 23.78)),  # 15
        (-19.812, 3.61, None),
        (-7.811, 1.5, (1.53071, 55.69)),
        (-22.765, d18, None),
        (0.0, 2.5, (1.51633, 64.14)),
        (0.0, 0.5, None),  # 20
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
