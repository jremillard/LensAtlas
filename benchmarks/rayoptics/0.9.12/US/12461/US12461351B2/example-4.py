"""US12461351B2/example-4: zoom lens, 22 elements, 45.22 to 129.97 mm, f/2.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d14, d21, d23, d26
    1: (45.22, 2.28, 27.16, 3.68, 36.16, 3.05, 19.75),
    2: (71.35, 2.28, 18.01, 29.08, 12.42, 9.14, 12.0),
    3: (129.97, 2.28, 10.12, 54.47, 4.27, 2.4, 1.49),
}

ASPHERES = {  # surface: K, A4, A6, A8
    26: (0.0, 1.12624e-06, -1.78417e-11, -6.44693e-14),
}  # fmt: skip


def rows(d14, d21, d23, d26):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1922.507, 5.86, (1.58913, 61.1)),  # 1
        (-286.21, 0.2, None),
        (498.754, 2.9, (1.6968, 55.5)),
        (104.455, 28.24, None),
        (-126.974, 2.35, (1.883, 40.8)),  # 5
        (296.167, 3.56, (1.95906, 17.5)),
        (-10606.9, 4.05, None),
        (-1724.57, 8.09, (1.497, 81.5)),
        (-101.685, 0.3, None),
        (158.9, 2.3, (1.84669, 23.9)),  # 10
        (85.064, 10.41, (1.497, 81.5)),
        (-249.215, 0.2, None),
        (78.263, 10.96, (1.713, 53.9)),
        (629.155, d14, None),
        (-407.678, 1.3, (1.53775, 74.7)),  # 15
        (44.75, 4.1, None),
        (-1003.011, 1.2, (1.65412, 39.7)),
        (41.0, 5.86, (1.80808, 22.7)),
        (117.4, 5.08, None),
        (-50.491, 1.3, (1.56883, 56.4)),  # 20
        (-181.162, d21, None),
        (-70.107, 1.4, (1.43875, 94.7)),
        (3927.004, d23, None),
        (0.0, 2.4, None),  # 24: stop
        (91.798, 7.51, (1.8919, 37.1)),  # 25
        (-158.716, d26, None),
        (45.603, 6.39, (1.713, 53.9)),
        (278.988, 1.88, None),
        (104.458, 2.0, (1.85478, 24.8)),
        (28.971, 11.39, (1.43875, 94.7)),  # 30
        (-113.841, 3.61, None),
        (381.703, 7.57, (1.62041, 60.3)),
        (-33.958, 1.3, (1.8, 29.8)),
        (-178.262, 0.49, None),
        (114.848, 7.94, (1.89286, 20.4)),  # 35
        (-30.923, 1.2, (1.85025, 30.1)),
        (38.569, 10.34, None),
        (76.23, 3.33, (1.83481, 42.7)),
        (526.28, 53.6, None),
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
