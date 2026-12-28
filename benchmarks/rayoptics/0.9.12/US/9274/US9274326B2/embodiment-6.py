"""US9274326B2/embodiment-6: zoom lens, 7 elements, 3.342 to 15.576 mm, f/3.16 to 7.18. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14, d16
    1: (3.3418, 3.1557, 65.0872, 12.4104, 4.8766, 1.0, 0.517025),
    2: (7.2098, 4.42121, 29.909, 4.2618, 5.1148, 4.0999, 0.550076),
    3: (15.5763, 7.17692, 14.183, 0.5, 5.3871, 11.0837, 0.518387),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -7.60374e-04, 9.13481e-05, -3.04337e-06, 3.20084e-08, 0.0, 0.0, 0.0),
    4: (0.0, -1.68637e-03, 3.01662e-04, -1.17333e-05, 1.54893e-07, 0.0, 0.0, 0.0),
    5: (0.0, -1.80145e-03, 2.42995e-04, -1.73219e-05, 7.81719e-07, -3.98036e-08, 1.39848e-09, -1.8624e-11),
    6: (0.0, -1.2786e-03, 1.66886e-04, -1.32463e-05, 3.46614e-07, -2.02568e-09, 0.0, 0.0),
    11: (0.0, -4.67985e-03, 3.65903e-03, -2.24944e-04, 3.51473e-05, 9.47513e-07, 0.0, 0.0),
    12: (0.0, 3.28257e-03, 3.43065e-03, -8.45437e-05, 5.59021e-05, 0.0, 0.0, 0.0),
    13: (0.0, 1.93926e-03, -3.03323e-04, 1.72439e-05, -2.97228e-07, 0.0, 0.0, 0.0),
    14: (0.0, 1.34194e-03, -2.00903e-04, 3.99287e-06, 2.59728e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (17.0744, 0.3, (1.7725, 49.6)),  # 1
        (6.5152, 4.0062, None),
        (585.7459, 0.3, (1.8047, 41)),
        (8.0965, 0.7769, None),
        (6.4848, 1.286, (2.102, 16.8)),  # 5
        (8.711, d6, None),
        (0.0, -0.2, None),  # 7: stop
        (3.3386, 1.4364, (1.59282, 68.6)),
        (-20.1759, 0.4, (2.00272, 19.3)),
        (51.0496, 0.7853, None),  # 10
        (-5.3363, 0.6, (1.52996, 55.8)),
        (-4.6451, d12, None),
        (-5.7209, 0.8, (1.52996, 55.8)),
        (-9.6403, d14, None),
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
