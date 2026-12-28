"""US9274326B2/embodiment-8: zoom lens, 8 elements, 3.362 to 15.677 mm, f/3.22 to 7.18. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14, d18
    1: (3.3625, 3.22437, 64.2153, 12.7263, 2.8234, 2.283, 0.498999),
    2: (7.2572, 4.49045, 29.7286, 4.4252, 3.1652, 5.2245, 0.529729),
    3: (15.677, 7.18257, 14.5799, 0.5, 4.251, 11.0231, 0.472135),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -4.48117e-03, 3.25755e-04, -1.13041e-05, 1.79883e-07, -1.00756e-09, 0.0, 0.0),
    4: (0.0, -4.28795e-03, 2.92617e-04, -7.2178e-06, 3.54352e-08, 0.0, 0.0, 0.0),
    5: (0.0, -2.11899e-04, 3.38194e-05, -4.93255e-06, 3.78156e-07, -2.32827e-08, 8.83376e-10, -1.47055e-11),
    6: (0.0, -5.8113e-04, 8.55558e-05, -9.17056e-06, 3.97899e-07, -7.09442e-09, 0.0, 0.0),
    11: (0.0, -5.48904e-03, 7.59798e-04, 1.7973e-04, -1.15141e-05, 9.47513e-07, 0.0, 0.0),
    12: (0.0, 1.65468e-03, 1.7131e-03, 1.4888e-04, 4.57085e-05, 0.0, 0.0, 0.0),
    13: (0.0, -6.63388e-03, 2.5292e-03, -4.80569e-05, -7.76933e-06, -1.20178e-19, 0.0, 0.0),
    14: (0.0, -5.46239e-03, 2.09281e-03, -6.75217e-05, 4.08703e-08, -6.14282e-19, 0.0, 0.0),
    15: (0.0, -7.25468e-03, 9.4119e-04, -3.92942e-05, 5.49659e-07, 0.0, 0.0, 0.0),
    16: (0.0, -8.46392e-03, 9.62834e-04, -3.97087e-05, 4.93654e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (15.2032, 0.3, (1.883, 40.8)),  # 1
        (6.0907, 3.764, None),
        (18.3096, 0.3, (1.8047, 41)),
        (5.9926, 0.6227, None),
        (7.0291, 1.3132, (2.102, 16.8)),  # 5
        (9.9976, d6, None),
        (0.0, -0.2, None),  # 7: stop
        (3.3583, 1.8775, (1.59282, 68.6)),
        (-55.7037, 0.4, (2.00272, 19.3)),
        (16.7317, 0.547, None),  # 10
        (13.4311, 0.6, (1.52996, 55.8)),
        (-109.9386, d12, None),
        (-11.8751, 0.6, (1.52996, 55.8)),
        (-36.8637, d14, None),
        (-19.1167, 0.6366, (1.52996, 55.8)),  # 15
        (-311.25, 0.31, None),
        (0.0, 0.6, (1.5168, 64.2)),
        (0.0, d18, None),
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
