"""US8279531B2/table-11: zoom lens, 9 elements, 5.06 to 22.06 mm, f/3.42 to 6.1. RayOptics 0.9.12.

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
    1: (5.06, 3.42015, 40.1023, 17.0557, 3.6, 2.6, 0.378154),
    2: (10.9688, 5.33715, None, 8.0561, 5.5359, 9.6637, 0.364351),
    3: (22.0602, 6.09987, None, 0.9, 12.7897, 9.566, 0.378749),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.01669e-04, 6.67457e-06, -5.20404e-08, 0.0),
    2: (0.0, -2.01288e-04, 4.19898e-06, 1.75627e-07, -2.12548e-09),
    9: (0.431402, -2.47963e-04, -8.89222e-06, 2.13615e-07, -9.80776e-09),
    14: (0.0, -7.68546e-04, -2.3554e-06, -4.09337e-07, 0.0),
    16: (0.0, 1.09701e-04, 1.20136e-05, -1.27262e-06, 0.0),
    18: (0.0, 2.3003e-04, 7.2881e-07, -2.881e-07, 0.0),
    19: (0.0, 7.77861e-04, -2.13214e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (32.169, 0.5, (1.85976, 40.6)),  # 1
        (8.8428, 2.4, None),
        (0.0, 8.2, (1.90366, 31.3)),
        (0.0, 1.659, None),
        (-8.8132, 0.4, (1.72916, 54.7)),  # 5
        (46.5279, 1.388, (1.84666, 23.8)),
        (-19.5211, d7, None),
        (0.0, -0.2, None),  # 8: stop
        (7.4488, 3.6334, (1.51443, 63.3)),
        (-27.3694, 0.3578, None),  # 10
        (11.7426, 2.1168, (1.497, 81.6)),
        (-13.2145, 0.4, (1.8061, 33.3)),
        (11.1957, 0.4213, None),
        (12.6419, 1.7954, (1.51443, 63.3)),
        (-15.8039, d15, None),  # 15
        (-22.3387, 1.0, (1.60602, 57.4)),
        (6.8807, d17, None),
        (11.221, 3.2726, (1.60602, 57.4)),
        (-17.0894, 3.0, None),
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
