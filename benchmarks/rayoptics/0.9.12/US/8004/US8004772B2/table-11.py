"""US8004772B2/table-11: zoom lens, 8 elements, 4.581 to 21.688 mm, f/2.91 to 6.13. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d19
    1: (4.5814, 2.90996, 43.6298, 13.7226, 2.4562, 3.7582, 0.415968),
    2: (10.3126, 4.76998, None, 4.3, 9.4832, 3.2161, 0.379256),
    3: (21.6875, 6.12631, None, 0.2, 21.8879, 2.6372, 0.402166),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -5.16032e-06, 1.36006e-06, -2.35032e-08, 9.64467e-12, 0.0, 0.0),
    2: (-1.21146, 9.42719e-04, 8.2248e-06, -3.73153e-06, 2.89294e-07, -9.56885e-09, 1.15064e-10),
    3: (0.0, 1.96871e-04, 9.09412e-06, -2.42115e-06, 1.68578e-07, -5.27161e-09, 6.24497e-11),
    5: (0.0, -5.8969e-04, -2.66456e-05, -4.67652e-06, 2.49299e-06, -4.37504e-07, 2.60253e-08),
    14: (0.0, 3.98783e-04, -4.87903e-05, 2.32347e-06, 4.49831e-08, -3.64603e-09, 0.0),
    15: (0.0, 4.95733e-04, -5.52926e-05, 4.07254e-06, -8.39574e-08, -3.60474e-10, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (277.611, 1.06, (1.8047, 41)),  # 1
        (5.186, 1.732, None),
        (9.154, 1.98, (1.99537, 20.7)),
        (17.36, d4, None),
        (5.094, 1.55, (1.8729, 40.8)),  # 5
        (117.925, 0.15, None),
        (16.28, 1.05, (1.72916, 54.7)),
        (-13.605, 0.01, (1.56732, 42.8)),
        (-13.605, 0.4, (1.76182, 26.6)),
        (3.748, 0.583, None),  # 10
        (28.274, 1.03, (1.6968, 55.5)),
        (-16.705, 0.4, None),
        (0.0, d13, None),  # 13: stop
        (-116.084, 1.407, (1.68863, 52.8)),
        (-12.245, d15, None),  # 15
        (0.0, 0.28, (1.5168, 64.2)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.5168, 64.2)),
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
