"""US10018814B2/example-8: zoom lens, 15 elements, 16.48 to 58.2 mm, f/2.88 to 4.6. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d18, d20, d28
    1: (16.48, 2.88, 40.8, 1.0, 20.211, 3.0, 2.763, 13.038),
    2: (34.52, 4.0, None, 13.111, 6.075, 4.0, 7.962, 26.069),
    3: (58.2, 4.6, None, 25.0, 1.169, 12.524, 10.565, 33.683),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.63019e-05, 2.0387e-07, -6.42078e-10, -2.02412e-11),
    7: (0.0, -6.2369e-05, 3.31714e-07, -2.89054e-09, 0.0),
    10: (0.0, -3.57796e-05, -1.16911e-08, 2.44047e-10, -3.29234e-12),
    16: (0.0, 3.71472e-05, 4.0958e-08, 1.14439e-10, -6.41586e-14),
    21: (0.0, -6.1592e-05, -4.51551e-07, 1.01307e-08, -4.84337e-11),
    22: (0.0, -6.60557e-05, -7.74103e-07, 2.02734e-08, -1.2633e-10),
    24: (0.0, -8.16006e-06, 2.18577e-07, -6.23271e-09, 4.73302e-11),
}  # fmt: skip


def rows(d3, d9, d18, d20, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (52.01929, 1.5, (1.94594, 18)),  # 1
        (38.70649, 6.705, (1.804, 46.6)),
        (208.84711, d3, None),
        (54.86747, 1.0, (1.804, 46.6)),
        (10.90252, 9.493, None),  # 5
        (-29.74452, 1.0, (1.72903, 54)),
        (85.46789, 0.533, None),
        (62.70343, 2.179, (1.94594, 18)),
        (-203.90514, d9, None),
        (52.30971, 3.2, (1.72903, 54)),  # 10
        (-35.75411, 1.8, None),
        (0.0, 1.5, None),  # 12: stop
        (47.59945, 3.6, (1.48749, 70.3)),
        (54.0, 1.0, (1.78472, 25.6)),
        (25.22974, 1.2, None),  # 15
        (51.22589, 1.186, (1.72903, 54)),
        (14.51681, 6.03, (1.49782, 82.6)),
        (-19.84549, d18, None),
        (35.07568, 1.811, (1.49782, 82.6)),
        (102.41627, d20, None),  # 20
        (44.70967, 2.605, (1.55332, 71.7)),
        (-956.47865, 1.5, None),
        (-53.34248, 1.0, (1.8208, 42.7)),
        (23.47902, 4.995, None),
        (35.66383, 3.53, (1.59319, 67.9)),  # 25
        (-477.30582, 7.997, None),
        (69.46909, 4.2, (1.48749, 70.3)),
        (-64.23027, d28, None),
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
