"""US8014079B2/table-14: zoom lens, 9 elements, 4.658 to 34.899 mm, f/3.33 to 6.1. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d15, d17, d19
    1: (4.6576, 3.3326, 41.3036, 0.33, 11.409, 4.6839, 3.9296, 0.514296),
    2: (12.7517, 4.94447, None, 5.7469, 4.9031, 11.7645, 3.6064, 0.557613),
    3: (34.8992, 6.09992, None, 12.9724, 0.89, 16.7268, 3.5415, 0.600422),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -8.3477e-07, 1.13255e-06, -5.18382e-08, 1.27635e-09, -1.64233e-11, 8.67465e-14),
    5: (0.0, -3.64588e-04, 4.20072e-07, 1.56619e-06, -4.30252e-07, 3.19141e-08, -9.4102e-10),
    11: (0.0, -6.77598e-04, 1.00616e-04, -2.5133e-05, 4.59265e-06, 2.30563e-07, -8.03443e-08),
    12: (0.0, 1.60943e-03, 2.6081e-04, -8.00584e-05, 1.92232e-05, -1.16911e-06, -4.40691e-08),
    16: (0.0, 1.71968e-04, -2.4129e-05, 2.29268e-06, -5.46761e-08, 0.0, 0.0),
    17: (0.0, 3.13341e-04, -4.75187e-05, 3.2546e-06, -7.11414e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.2856, 0.65, (1.84666, 23.8)),  # 1
        (12.3532, 2.7951, (1.68863, 52.8)),
        (-346.3167, d3, None),
        (0.0, 0.3, (1.8047, 41)),
        (4.7106, 2.681, None),  # 5
        (-14.5343, 0.3, (1.816, 46.6)),
        (40.3358, 0.2655, None),
        (13.6346, 0.9625, (1.94595, 18)),
        (-567.2121, d9, None),
        (0.0, 0.3, None),  # 10: stop
        (4.4768, 2.6631, (1.51845, 70)),
        (-14.9696, 0.1, None),
        (5.1029, 0.841, (1.618, 63.4)),
        (8.0869, 0.4, (1.84666, 23.8)),
        (3.4793, d15, None),  # 15
        (24.4622, 1.3422, (1.58332, 59.1)),
        (-23.7328, d17, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d19, None),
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
