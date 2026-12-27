"""US8432618B2/embodiment-3: zoom lens, 11 elements, 4.748 to 91.688 mm, f/2.9 to 4.64. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d20, d22
    1: (4.7485, 2.89958, 38.8253, 0.6, 28.7871, 4.9487, 7.2273, 0.910273),
    2: (30.0011, 3.70329, None, 21.3268, 4.7044, 6.293, 14.9939, 0.889049),
    3: (91.6883, 4.63694, None, 29.9805, 2.1, 21.9349, 4.5485, 0.888759),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.01434e-05, -2.07152e-07, -8.16499e-09, 5.0093e-11),
    7: (0.0, 7.45194e-05, -2.14902e-06, 2.34958e-07, -4.86509e-09),
    15: (0.0, -4.76896e-04, -8.13015e-06, -6.88452e-07, 1.23317e-08),
    18: (0.0, -2.06222e-05, 1.34005e-06, -2.15312e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.06365, 1.15, (1.84666, 23.8)),  # 1
        (33.77211, 5.331, (1.497, 81.6)),
        (-359.8534, 0.15, None),
        (29.08304, 3.4, (1.72916, 54.7)),
        (70.91069, d5, None),  # 5
        (161.3924, 1.4, (1.85135, 40.1)),
        (7.61723, 3.8344, None),
        (-33.7615, 0.8, (1.7725, 49.6)),
        (13.4549, 0.7486, None),
        (13.93989, 2.1, (1.92286, 20.9)),  # 10
        (218.532, d11, None),
        (0.0, 1.2, None),  # 12: stop
        (6.74429, 2.0, (1.497, 81.6)),
        (78.71621, 2.6, None),
        (13.2566, 1.7, (1.74993, 45.4)),  # 15
        (-11.91012, 0.45, (1.8061, 33.3)),
        (9.13979, d17, None),
        (16.3954, 2.9, (1.60602, 57.4)),
        (-12.741, 0.55, (1.68893, 31.2)),
        (-39.24927, d20, None),  # 20
        (0.0, 0.9, (1.51633, 64)),
        (0.0, d22, None),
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
