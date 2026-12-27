"""US10209485B2/example-2: four-element miniature lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 42.0
EPD = 2.49 / 2.1

L1 = (1.5443, 55.86)
L2 = (1.6503, 21.54)
L3 = L4 = (1.5348, 55.66)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A16
    (0.0, -0.113, None),
    (1.198, 0.489, L1, 0.0, 1.539e-02, -4.73e-01, 1.627e+00, -3.099e+00),
    (5.731, 0.279, None, 0.0, -2.5e-01, 9.864e-03, -2.204e+00, 2.885e+00, -1.261e+00),
    (-2.91, 0.22, L2, 0.0, -6.829e-01, -4.013e-01, -3.979e+00, 2.096e+01, -2.001e+01),
    (-7.565, 0.14, None, -9.778, 5.805e-02, -2.37e+00, 7.204e+00, -1.272e+01, 1.911e+01, -1.214e+01),
    (-1.977, 0.569, L3, 0.0, 9.336e-01, -2.34e+00, 3.477e+00, -2.589e+00, 7.206e-01),
    (-0.693, 0.03, None, -4.649, -3.942e-01, 1.337e+00, -2.342e+00, 3.06e+00, -2.473e+00, 1.041e+00, -1.758e-01),
    (1.977, 0.44, L4, 0.0, -6.217e-01, 5.986e-01, -5.156e-01, 3.681e-01, -1.661e-01, 3.987e-02, -3.905e-03),
    (0.625, 0.248, None, -5.14, -2.72e-01, 2.579e-01, -1.953e-01, 9.881e-02, -3.148e-02, 5.587e-03, -4.136e-04),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.664, None),
]  # fmt: skip


def build(rows, stop):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if i == stop:
            sm.set_stop()
        if shape:
            conic, *terms = shape
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    return opm["analysis_results"]["parax_data"].fod.efl


lens = build(ROWS, stop=1)
out = {"f": focal_length(lens)}
for number in (2, 3, 4):
    first = 2 * number - 1  # position in ROWS
    out[f"f_element{number}"] = focal_length(build(ROWS[first : first + 2], stop=1))
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
out["ih"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
