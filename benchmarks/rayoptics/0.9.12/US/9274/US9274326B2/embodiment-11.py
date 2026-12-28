"""US9274326B2/embodiment-11: zoom lens, 7 elements, 3.595 to 16.682 mm, f/2.83 to 7.2. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d16
    1: (3.5955, 2.83057, 50.5735, 12.298, 2.3252, 1.6, 0.526299),
    2: (7.7081, 4.11051, 26.7023, 3.8976, 3.2593, 4.3834, 0.551432),
    3: (16.6816, 7.19689, 13.3603, 0.5, 2.3, 14.5417, 0.529913),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.5571e-03, -5.55554e-05, 8.13001e-07, -5.16454e-09, 0.0, 0.0, 0.0),
    2: (0.0, 9.93804e-04, 3.22831e-05, -8.61786e-07, -1.1059e-07, 0.0, 0.0, 0.0),
    3: (0.0, -4.7311e-04, 6.98924e-05, -5.72653e-06, 3.68389e-07, -1.60896e-08, 3.88946e-10, -3.95616e-12),
    4: (0.0, -5.05344e-04, 7.87312e-05, -6.64803e-06, 3.20949e-07, -6.54684e-09, 0.0, 0.0),
    9: (0.0, -1.00356e-02, -4.23711e-03, 1.10553e-03, -5.10811e-04, 7.74125e-05, 0.0, 0.0),
    10: (0.0, -5.82345e-03, -2.17327e-03, -7.89908e-04, 1.79971e-04, 0.0, 0.0, 0.0),
    11: (0.0, -5.2685e-03, 9.15284e-04, -4.86427e-05, -3.75981e-06, 0.0, 0.0, 0.0),
    12: (0.0, -4.64467e-03, 7.46853e-04, -2.92234e-05, -3.45687e-06, 0.0, 0.0, 0.0),
    13: (0.0, 6.55072e-05, 5.5636e-05, -2.07669e-06, 4.60303e-08, 0.0, 0.0, 0.0),
    14: (0.0, 3.18851e-03, -7.03962e-05, -3.34723e-07, 5.98192e-08, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (2000.0, 0.3, (1.8047, 41)),  # 1
        (5.2315, 4.253, None),
        (8.5723, 2.3694, (2.102, 16.8)),
        (9.8971, d4, None),
        (0.0, -0.2, None),  # 5: stop
        (3.5913, 2.9142, (1.59282, 68.6)),
        (-10.5495, 0.4, (1.92286, 20.9)),
        (-295.4639, 0.383, None),
        (3.3774, 0.6, (1.52996, 55.8)),
        (2.751, d10, None),  # 10
        (36.4095, 0.6, (1.52996, 55.8)),
        (9.3616, d12, None),
        (41.49, 2.2, (1.52996, 55.8)),
        (-6.7565, 0.31, None),
        (0.0, 0.6, (1.5168, 64.2)),  # 15
        (0.0, d16, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
