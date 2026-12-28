"""US10663703B2/data-2: zoom lens, 19 elements, 28.91 to 67.89 mm, f/2.05 to 2.06. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d33
    1: (28.91, 2.05, 36.81, 3.86, 14.92, 5.66, 19.57),
    2: (42.97, 2.05, 26.72, 16.61, 8.44, 2.61, 25.9),
    3: (67.89, 2.06, 17.68, 29.64, 2.27, 0.95, 33.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 4.40628e-06, -2.80374e-09, 3.12113e-12, 2.43107e-15, -2.17038e-18),
    13: (0.0, -2.3614e-06, -1.08356e-09, -1.99552e-11, 1.00829e-13, -1.77388e-16),
    18: (0.0, 2.15576e-06, -2.33619e-09, -1.8204e-12, -1.99976e-16, 4.53234e-18),
    29: (0.0, -4.82313e-05, 1.54634e-08, 3.00393e-10, -1.04531e-12, 1.51938e-15),
    30: (0.0, -2.82244e-05, 5.87972e-08, 2.35247e-10, -8.07024e-13, 9.5668e-16),
}  # fmt: skip


def rows(d5, d13, d21, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (149.047, 2.1, (1.8081, 22.8)),  # 1
        (68.781, 8.93, (1.72916, 54.7)),
        (223.676, 0.15, None),
        (58.98, 8.28, (1.7725, 49.6)),
        (159.657, d5, None),  # 5
        (176.499, 1.5, (1.76902, 49.3)),
        (20.208, 9.19, None),
        (-63.499, 0.9, (1.76385, 48.5)),
        (24.792, 8.37, (1.85478, 24.8)),
        (-55.595, 1.57, None),  # 10
        (-41.903, 5.18, (1.48749, 70.2)),
        (-19.594, 1.2, (1.883, 40.8)),
        (-74.922, d13, None),
        (0.0, 0.3, None),  # 14: stop
        (64.431, 4.46, (1.72916, 54.7)),  # 15
        (0.0, 0.15, None),
        (40.646, 8.99, (1.804, 46.6)),
        (-88.16, 4.14, None),
        (-47.78, 1.5, (1.738, 32.3)),
        (25.016, 7.71, (1.497, 81.5)),  # 20
        (248.46, d21, None),
        (33.078, 6.71, (1.43875, 94.7)),
        (-469.348, 0.15, None),
        (40.254, 6.46, (1.59522, 67.7)),
        (-101.746, 0.3, None),  # 25
        (59.526, 4.51, (1.497, 81.5)),
        (-177.956, 1.0, (1.8061, 33.3)),
        (44.079, 4.23, None),
        (-1000.0, 3.0, (1.854, 40.4)),
        (109.178, 3.26, None),  # 30
        (-45.198, 1.2, (1.48749, 70.2)),
        (45.131, 6.42, (2.001, 29.1)),
        (-169.151, d33, None),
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
