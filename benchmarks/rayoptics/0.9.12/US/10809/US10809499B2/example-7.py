"""US10809499B2/example-7: eight-element 10.11 mm f/1.2 camera lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 34.0

A = (1.5443, 55.86)
B = (1.5348, 55.66)
C = (1.6503, 21.54)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A16
    (10.402, 1.5, A, -0.2764, -4.787e-04, -6.87e-05, 5.218e-06, -1.856e-07, 1.11e-09, 0, 0),
    (-20.361, 0.005, None, -9.059, 4.425e-05, 5.482e-05, -3.296e-06, 3.192e-08, -1.753e-11, 0, 0),
    (0.0, 0.03, None),  # 3, stop
    (55.788, 1.0, B, 52.06, 1.101e-03, -2.443e-05, 3.312e-06, -3.036e-07, 5.05e-09, 0, 0),
    (-580.859, 0.028, None, 0.0, -1.12e-04, -3.613e-06, -4.778e-06, 1.336e-07, -3.009e-10, 0, 0),
    (6.296, 0.695, C, 0.0, -8.629e-03, 7.967e-04, -5.73e-05, 1.704e-06, -9.932e-09, 0, 0),
    (4.057, 1.303, None, 0.0, -1.105e-02, 8.693e-04, -7.483e-05, 3.067e-06, -7.107e-08, -1.132e-10, 0),
    (50.551, 1.425, B, 0.0, 5.15e-04, -2.429e-04, 1.449e-05, -7.901e-07, -2.307e-09, 0, 0),
    (-94.325, 0.217, None, 0.0, -1.316e-03, -1.685e-04, -1.08e-06, 3.381e-07, -1.198e-08, 0, 0),
    (9.374, 1.016, B, 0.0, -5.112e-03, -2.888e-05, -3.473e-06, 2.746e-07, 0, 0, 0),
    (9.164, 1.085, None, 0.0, -4.196e-03, -4.279e-05, -6.38e-07, 0, 0, 0, 0),
    (57.036, 1.611, A, 0.0, -7.192e-04, 1.68e-04, -2.502e-05, 6.781e-07, 0, 0, 0),
    (-5.241, 0.03, None, -2.951, -4.503e-05, 8.623e-05, -1.371e-05, 3.956e-07, 4.65e-09, 0, 0),
    (17.166, 1.571, C, 0.0, -1.324e-03, -3.618e-05, -2.444e-05, 2.934e-06, -1.303e-07, 2.047e-09, 0),
    (7.582, 1.191, None, 0.0, -1.769e-03, -2.721e-04, 2.353e-05, -1.042e-06, 2.771e-08, -4.203e-10, 2.781e-12),
    (12.898, 1.041, B, 0.0, -8.461e-03, 1.614e-04, 9.954e-06, -4.939e-07, 8.192e-09, -4.839e-11, 0),
    (4.278, 0.62, None, -4.467, -5.138e-03, 2.141e-04, -6.403e-06, 1.343e-07, -1.604e-09, 7.75e-12, 0),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.608, None),
]  # fmt: skip


def build(rows, epd, angle, stop):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == stop:
            sm.set_stop()
        if shape:
            conic, *terms = shape
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    return opm["analysis_results"]["parax_data"].fod.efl


lens = build(ROWS, 10.11 / 1.2, HALF_FIELD, 3)
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)

out = {"f": focal_length(lens)}
for number, first in ((7, 14), (8, 16), (4, 8), (5, 10), (6, 12)):  # first surface of element
    out[f"f_element{number}"] = focal_length(build(ROWS[first - 1 : first + 1], 0.1, 1.0, 1))
out["ih"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
