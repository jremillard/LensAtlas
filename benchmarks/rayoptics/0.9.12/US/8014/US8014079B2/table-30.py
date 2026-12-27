"""US8014079B2/table-30: zoom lens, 9 elements, 4.733 to 34.728 mm, f/3.21 to 6.09. RayOptics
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
    1: (4.7328, 3.21434, 40.686, 0.33, 10.5677, 4.2303, 4.4542, 0.51302),
    2: (12.8278, 4.54698, None, 6.4862, 4.6157, 10.6474, 4.3871, 0.548727),
    3: (34.7285, 6.09156, None, 12.3667, 0.89, 17.9842, 2.75, 0.608886),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 1.21907e-05, 3.74595e-07, -3.21598e-08, 1.2483e-09, -2.30303e-11, 1.61103e-13),
    5: (0.0, -3.95422e-04, -6.72308e-05, 1.49718e-05, -1.83662e-06, 1.03246e-07, -2.43887e-09),
    11: (0.0, -1.20975e-03, 6.77348e-05, -3.25317e-05, 4.71109e-06, 2.09095e-07, -6.47252e-08),
    12: (0.0, 8.41212e-04, 2.10864e-04, -7.78307e-05, 1.33614e-05, -3.80272e-07, -6.17202e-08),
    16: (0.0, 1.10298e-03, -8.78743e-05, 3.90375e-06, -9.32794e-08, 0.0, 0.0),
    17: (0.0, 1.40125e-03, -1.15319e-04, 4.35142e-06, -9.14863e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.1713, 0.65, (1.84666, 23.8)),  # 1
        (12.2277, 2.9893, (1.68863, 52.8)),
        (-212.5029, d3, None),
        (-355.7561, 0.3, (1.8047, 41)),
        (4.5431, 2.6749, None),  # 5
        (-12.8317, 0.3, (1.816, 46.6)),
        (74.1805, 0.2405, None),
        (14.454, 1.0126, (1.94595, 18)),
        (-110.0957, d9, None),
        (0.0, 0.3, None),  # 10: stop
        (4.5429, 2.4643, (1.51835, 70.3)),
        (-11.5578, 0.1, None),
        (5.4599, 0.7651, (1.618, 63.4)),
        (7.7538, 0.4, (1.84666, 23.8)),
        (3.4599, d15, None),  # 15
        (15.1998, 1.5373, (1.58332, 59.1)),
        (-45.541, d17, None),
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
