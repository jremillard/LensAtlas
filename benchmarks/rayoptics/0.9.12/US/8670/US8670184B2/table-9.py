"""US8670184B2/table-9: zoom lens, 5 elements, 4 to 27.2 mm, f/3.6 to 6.6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11, d15
    1: (4.0, 3.6, 44.7, 19.728, 3.124, 3.484, 0.593303),
    2: (11.99, 6.3, 17.8, 4.665, 13.282, 3.576, 0.591573),
    3: (27.2, 6.6, 8.1, 0.732, 32.446, 2.386, 0.611077),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.253e-04, -8.144e-06, 3.888e-08, 0.0),
    2: (0.0, -1.568e-04, 1.473e-05, 6.298e-07, -3.613e-08),
    3: (0.0, -7.426e-04, 5.422e-06, 1.027e-06, -2.746e-08),
    4: (0.0, -6.045e-04, 3.726e-07, 5.781e-07, -1.744e-08),
    6: (-4.281, 2.505e-03, -7.799e-05, 1.04e-06, 0.0),
    7: (0.0, 1.134e-03, -8.692e-05, 2.121e-06, 0.0),
    8: (0.0, 1.193e-04, -1.145e-05, -5.056e-06, 2.107e-07),
    9: (0.0, -1.005e-03, 3.157e-04, -5.162e-05, 2.334e-06),
    10: (0.0, 6.925e-04, -2.286e-05, 1.024e-06, -1.289e-08),
    11: (0.0, 1.052e-03, -3.954e-05, 1.635e-06, -2.319e-08),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-46.234, 0.6, (1.72916, 54.7)),  # 1
        (6.158, 2.401, None),
        (10.569, 1.922, (1.63548, 23.9)),
        (26.762, d4, None),
        (0.0, 0.55, None),  # 5: stop
        (5.51, 2.363, (1.4971, 81.6)),
        (-13.613, 0.05, None),
        (7.409, 2.163, (1.6415, 19)),
        (3.729, d9, None),
        (34.624, 1.9, (1.54358, 55.7)),  # 10
        (-17.072, d11, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.56, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d15, None),  # 15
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
