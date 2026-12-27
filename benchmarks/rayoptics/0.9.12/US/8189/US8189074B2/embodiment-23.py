"""US8189074B2/embodiment-23: zoom lens, 10 elements, 14.302 to 43.947 mm, f/3.6 to 5.75. RayOptics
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
STOP = 12  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d6, d8, d12, d15, d19
    1: (14.3017, 3.60063, 39.8681, 31.7378, 3.7589, 2.8, 10.6603, 14.948832),
    2: (24.8417, 4.70064, None, 11.6595, 4.8874, 5.2843, 6.3685, 23.591471),
    3: (43.9469, 5.75092, None, 1.5, 3.3845, 8.9492, 2.6942, 36.37876),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 1.48389e-04, 1.86271e-06, 7.47459e-09, 4.54402e-10),
    8: (0.0, 1.47193e-04, 2.02307e-06, 3.8249e-09, 6.95792e-10),
    17: (0.0, 3.95339e-05, 5.52587e-07, -5.12231e-09, 4.48625e-11),
}  # fmt: skip


def rows(d6, d8, d12, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (72.5505, 1.4, (1.8042, 46.5)),  # 1
        (22.6883, 4.9731, None),
        (-219.343, 1.0, (1.8042, 46.5)),
        (18.4932, 0.3543, None),
        (19.0578, 3.7846, (1.84666, 23.8)),  # 5
        (68.0334, d6, None),
        (117.8794, 1.5395, (1.68966, 53)),
        (-54.5277, d8, None),
        (13.4812, 1.0, (1.92286, 20.9)),
        (9.285, 2.2194, (1.72916, 54.7)),  # 10
        (49.0793, 1.1971, None),
        (0.0, d12, None),  # 12: stop
        (-99.2744, 0.7, (1.71736, 29.5)),
        (8.785, 1.7545, (1.84666, 23.8)),
        (22.2576, d15, None),  # 15
        (51.332, 2.3115, (1.60602, 57.4)),
        (-28.7851, 1.9294, None),
        (-11.1153, 1.0, (1.48749, 70.4)),
        (-14.6771, d19, None),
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
