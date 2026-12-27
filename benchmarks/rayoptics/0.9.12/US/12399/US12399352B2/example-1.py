"""US12399352B2/example-1: zoom lens, 13 elements, 18.5 to 53.01 mm, f/4.11 to 6.48. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d2, d10, d19, d21, d23, d25
    1: (18.5, 4.11, 49.17, 0.63, 27.81, 3.73, 4.59, 5.64, 19.52),
    2: (32.06, 5.27, None, 10.4, 11.33, 2.78, 5.54, 22.49, 17.08),
    3: (53.01, 6.48, None, 25.55, 1.63, 1.22, 7.1, 34.09, 24.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, 1.7082e-05, 1.17704e-06, -1.93813e-08, 1.18524e-10),
    23: (0.0, 2.23932e-05, 7.39253e-07, -9.96858e-09, 4.35328e-11),
}  # fmt: skip


def rows(d2, d10, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (65.219, 4.71, (1.62299, 58.1)),  # 1
        (282.412, d2, None),
        (140.41, 1.5, (1.8707, 40.7)),
        (17.508, 4.66, None),
        (43.349, 1.3, (1.7725, 49.6)),  # 5
        (20.537, 6.65, None),
        (-37.386, 1.2, (1.497, 81.6)),
        (53.63, 0.25, None),
        (35.855, 5.36, (1.91082, 35.3)),
        (-78.718, d10, None),  # 10
        (-196.351, 2.9, (1.59282, 68.6)),
        (-46.465, 2.94, None),
        (0.0, 0.99, None),  # 13: stop
        (32.882, 3.59, (1.55032, 75.5)),
        (-17.323, 1.0, (1.8042, 46.5)),  # 15
        (-61.956, 3.37, None),
        (28.359, 1.0, (1.8707, 40.7)),
        (13.927, 6.28, (1.5941, 60.5)),
        (-42.827, d19, None),
        (31.004, 1.2, (1.8707, 40.7)),  # 20
        (15.532, d21, None),
        (-48.387, 2.5, (1.5311, 55.9)),
        (-48.784, d23, None),
        (-64.185, 4.54, (1.51742, 52.2)),
        (-34.142, d25, None),  # 25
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
