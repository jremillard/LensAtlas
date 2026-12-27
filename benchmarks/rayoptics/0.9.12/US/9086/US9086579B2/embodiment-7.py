"""US9086579B2/embodiment-7: zoom lens, 6 elements, 5.199 to 19.27 mm, f/3.16 to 6.79. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d14
    1: (5.1986, 3.16472, 37.4101, 11.5554, 3.6829, 2.8857, 0.412454),
    2: (9.9948, 4.41652, None, 4.3796, 8.2387, 2.7113, 0.391891),
    3: (19.2696, 6.78785, None, 0.5, 16.5344, 2.8213, 0.373358),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -1.42338e-04, 4.38191e-05, -9.30563e-06, 7.86242e-07, -4.15479e-08, 8.76075e-10, 6.2141e-12),
    4: (0.0, -4.61356e-04, 4.81903e-06, -3.02859e-06, -3.22742e-08, 6.22407e-09, 0.0, 0.0),
    9: (0.0, -4.86221e-03, 7.27221e-05, -2.92714e-04, 7.11677e-05, -6.0983e-06, 0.0, 0.0),
    11: (0.0, 6.20292e-05, 4.59789e-05, -3.57498e-07, -1.90404e-07, 6.34574e-09, 0.0, 0.0),
    12: (0.0, 7.00267e-04, -3.95506e-05, 8.15756e-06, -6.00854e-07, 1.35389e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (114.7161, 0.3, (1.72916, 54.7)),  # 1
        (5.0969, 1.3716, None),
        (7.316, 1.4811, (1.6069, 27)),
        (16.0814, d4, None),
        (0.0, -0.2, None),  # 5: stop
        (4.1954, 1.6905, (1.72916, 54.7)),
        (-5.9966, 0.4, (1.62004, 36.3)),
        (13.5998, 0.4897, None),
        (7.3609, 0.9577, (1.6069, 27)),
        (3.7745, d10, None),  # 10
        (147.8988, 1.6864, (1.52996, 55.8)),
        (-10.1567, d12, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d14, None),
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
