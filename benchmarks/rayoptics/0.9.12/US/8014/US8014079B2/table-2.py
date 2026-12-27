"""US8014079B2/table-2: zoom lens, 9 elements, 4.614 to 34.576 mm, f/3.6 to 6.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d15, d17, d19
    1: (4.6144, 3.60485, 40.242, 0.3, 9.4785, 3.15, 3.8949, 4.5557, 0.901691),
    2: (12.6373, 5.00754, None, 7.1976, 1.8338, 3.15, 8.7628, 6.0178, 0.922871),
    3: (34.5762, 6.10263, None, 14.9737, 0.3, 1.47, 17.2798, 2.7659, 0.967033),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 9.73935e-06, 2.01529e-07, -6.57286e-09, 4.68826e-11, 1.10311e-12, -1.55602e-14),
    5: (0.0, -5.00762e-04, -6.90163e-05, 2.16078e-05, -3.70181e-06, 2.74194e-07, -7.99916e-09),
    11: (0.0, -2.89479e-04, 4.08999e-05, 1.11002e-06, -6.50928e-08, -3.06626e-10, -7.38863e-16),
    12: (0.0, 1.51249e-03, 1.03975e-04, -2.90138e-06, 7.94844e-07, -1.32978e-08, -1.27569e-15),
    16: (0.0, -6.52563e-04, 9.96884e-05, -7.95833e-06, 1.69209e-07, 0.0, 0.0),
    17: (0.0, -6.32636e-04, 9.7608e-05, -8.09954e-06, 1.75608e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (15.528, 0.5, (1.84666, 23.8)),  # 1
        (11.7392, 2.6087, (1.58332, 59.1)),
        (1209.6033, d3, None),
        (213.9719, 0.3, (1.8047, 41)),
        (4.3134, 2.3683, None),  # 5
        (-12.0292, 0.3, (1.74993, 45.4)),
        (56.7803, 0.2242, None),
        (13.6382, 0.9993, (1.99537, 20.7)),
        (-84.0416, d9, None),
        (0.0, d10, None),  # 10: stop
        (5.1832, 3.4237, (1.51835, 70.3)),
        (-14.4673, 0.1114, None),
        (6.4142, 0.9474, (1.60602, 57.4)),
        (13.28, 0.3, (1.84666, 23.8)),
        (4.7113, d15, None),  # 15
        (21.1427, 1.3465, (1.51835, 70.3)),
        (-27.4022, d17, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d19, None),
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
