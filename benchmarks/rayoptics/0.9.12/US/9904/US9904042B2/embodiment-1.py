"""US9904042B2/embodiment-1: zoom lens, 14 elements, 3.71 to 207.767 mm, f/2.9 to 6.1. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d21, d25, d27, d29, d31
    1: (3.7098, 2.9002, 47.7568, 0.5, 41.9101, 2.4927, 2.0073, 2.0, 5.6287, 0.865388),
    2: (27.7644, 5.67685, None, 31.9869, 10.36, 18.6493, 9.8558, 5.0, 1.4076, 0.872981),
    3: (207.7671, 6.10109, None, 61.3438, 1.5, 32.5536, 3.004, 13.9874, 1.2683, 0.825862),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 6.42418e-05, 5.26538e-06, -8.74983e-08, 4.12908e-10),
    10: (0.0, 1.00415e-04, 3.41384e-06, -7.51738e-08, 3.89772e-10),
    14: (0.0, -5.21767e-05, -5.23261e-07, 2.42438e-09, -1.47501e-10),
    15: (0.0, 5.17974e-05, -5.38305e-07, -3.81085e-09, -2.33806e-11),
    22: (0.0, -1.51018e-05, 1.20032e-07, -1.2796e-08, -1.29107e-10),
    25: (0.0, -5.21956e-07, 1.99204e-07, -1.5059e-08, 6.63478e-11),
    26: (0.0, -6.60473e-05, 3.19059e-06, -3.64389e-07, 1.28053e-08),
    28: (0.0, -1.27868e-03, 4.29123e-05, -3.15128e-06, 3.42649e-08),
    29: (0.0, -8.50894e-04, 6.45084e-05, -3.84172e-06, 5.33891e-08),
}  # fmt: skip


def rows(d6, d12, d21, d25, d27, d29, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (86.0023, 1.35, (1.8061, 33.3)),  # 1
        (47.464, 0.01, (1.56732, 42.8)),
        (47.464, 4.4355, (1.497, 81.6)),
        (-1202.978, 0.2, None),
        (47.377, 3.4311, (1.497, 81.6)),  # 5
        (281.3797, d6, None),
        (547.8252, 0.7, (1.8042, 46.5)),
        (9.4165, 5.5554, None),
        (-16.5197, 0.7, (1.76681, 49.7)),
        (38.3482, 0.435, None),  # 10
        (20.8094, 2.0826, (1.94595, 18)),
        (947.2969, d12, None),
        (0.0, 0.5, None),  # 13: stop
        (11.7226, 2.8664, (1.58332, 59.1)),
        (-40.6251, 1.3897, None),  # 15
        (14.5181, 2.4519, (1.497, 81.6)),
        (-19.8765, 0.01, (1.56732, 42.8)),
        (-19.8765, 0.5, (1.8061, 33.3)),
        (11.2853, 1.3245, None),
        (-73.0993, 1.9048, (1.58144, 40.9)),  # 20
        (-14.3787, d21, None),
        (-25.3533, 0.6, (1.6355, 23.9)),
        (-54.0047, 0.2, None),
        (22.1439, 1.8054, (1.5441, 56.1)),
        (-40.0345, d25, None),  # 25
        (-162.844, 0.6, (1.5441, 56.1)),
        (15.5653, d27, None),
        (-31.0118, 1.6406, (1.5441, 56.1)),
        (-7.9593, d29, None),
        (0.0, 0.78, (1.5168, 64.2)),  # 30
        (0.0, d31, None),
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
