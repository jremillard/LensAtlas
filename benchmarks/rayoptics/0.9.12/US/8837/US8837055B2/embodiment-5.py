"""US8837055B2/embodiment-5: zoom lens, 16 elements, 46.35 to 164.901 mm, f/4.12 to 5.77. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d8, d10, d19, d26, d28
    1: (46.3498, 4.12014, 13.4141, 1.0941, 5.6914, 28.3599, 8.2829, 8.8123, 17.183464),
    2: (82.4153, 5.25371, None, 15.5107, 5.0619, 14.5728, 9.54, 7.5551, 17.183303),
    3: (164.9012, 5.76824, None, 30.7886, 3.3569, 1.0, 3.2591, 13.8361, 17.181809),
}

ASPHERES = {  # surface: K, A4, A6
    11: (0.0, -9.71527e-06, -7.84804e-09),
    12: (0.0, 3.99238e-06, 1.21228e-08),
    17: (0.0, -2.08789e-05, -3.79883e-10),
}  # fmt: skip


def rows(d5, d8, d10, d19, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (64.4018, 1.0, (1.80518, 25.5)),  # 1
        (41.5547, 4.7975, (1.497, 81.6)),
        (-436.5364, 0.15, None),
        (58.6127, 3.2172, (1.48749, 70.4)),
        (-1454.7217, d5, None),  # 5
        (495.5653, 0.9, (1.8061, 33.3)),
        (15.5557, 2.195, (1.94595, 18)),
        (29.3582, d8, None),
        (-32.597, 0.7, (1.62041, 60.3)),
        (290.3313, d10, None),  # 10
        (18.9509, 4.0169, (1.7143, 38.9)),
        (-255.3369, 1.5115, None),
        (0.0, 1.5634, None),  # 13: stop
        (103.6272, 0.8, (1.90366, 31.3)),
        (13.3317, 3.8112, (1.497, 81.6)),  # 15
        (222.1471, 7.3927, None),
        (23.2338, 3.8576, (1.5067, 70.5)),
        (-25.6301, 0.8, (1.80518, 25.5)),
        (-34.0425, d19, None),
        (20.3288, 0.6, (1.83481, 42.7)),  # 20
        (13.0927, 3.133, None),
        (-32.1614, 0.6, (1.7725, 49.6)),
        (22.8062, 2.9762, (1.76182, 26.6)),
        (-38.1149, 0.15, None),
        (51.2937, 0.7394, (1.7725, 49.6)),  # 25
        (17.8849, d26, None),
        (17.4429, 3.2312, (1.5168, 64.2)),
        (29.6546, d28, None),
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
