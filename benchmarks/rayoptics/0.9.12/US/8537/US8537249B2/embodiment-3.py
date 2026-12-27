"""US8537249B2/embodiment-3: zoom lens, 14 elements, 46.35 to 169.751 mm, f/4.12 to 5.77. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d19, d21, d23, d25
    1: (46.3505, 4.12045, 13.2929, 1.3551, 26.7842, 2.5948, 24.275, 1.5, 15.050836),
    2: (88.7109, 4.94457, None, 14.9506, 13.1887, 6.2149, 17.7696, 4.3854, 15.049893),
    3: (169.7507, 5.76851, None, 27.1014, 1.0379, 2.6, 16.9871, 8.7829, 15.047671),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.55541e-05, -2.89455e-08, -4.68397e-10, -1.14625e-11),
    12: (0.0, 4.26859e-06, 5.46129e-08, -2.61559e-09, 2.0113e-12),
    17: (0.0, -2.19082e-05, 1.18133e-07, -4.30068e-09, 3.85076e-11),
}  # fmt: skip


def rows(d5, d10, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (54.4481, 4.1406, (1.48749, 70.4)),  # 1
        (-293.6756, 0.15, None),
        (36.9793, 1.0, (1.85026, 32.3)),
        (24.7697, 5.0, (1.497, 81.6)),
        (117.903, d5, None),  # 5
        (300.8667, 0.8, (1.8061, 33.3)),
        (13.1521, 2.5251, (1.94595, 18)),
        (24.7545, 1.7806, None),
        (-39.9809, 0.7, (1.8042, 46.5)),
        (95.9897, d10, None),  # 10
        (18.1384, 4.9773, (1.73077, 40.5)),
        (-250.0483, 1.6999, None),
        (0.0, 1.5, None),  # 13: stop
        (52.45, 0.8, (1.90366, 31.3)),
        (12.4801, 3.6599, (1.48749, 70.4)),  # 15
        (40.028, 1.6, None),
        (22.231, 4.8647, (1.58913, 61.3)),
        (-21.709, 0.7, (1.76182, 26.6)),
        (-34.2442, d19, None),
        (41.3947, 0.7, (1.7725, 49.6)),  # 20
        (15.8677, d21, None),
        (-27.2003, 0.8, (1.8042, 46.5)),
        (95.2405, d23, None),
        (51.1272, 4.0415, (1.84666, 23.8)),
        (-54.8913, d25, None),  # 25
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
