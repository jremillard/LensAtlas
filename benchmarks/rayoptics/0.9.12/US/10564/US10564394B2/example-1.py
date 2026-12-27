"""US10564394B2/example-1: six-element wide-angle lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 59.9
EPD = 1.74 / 2.42

L1 = L2 = (1.5443, 55.86)
L3 = (1.651, 21.52)
L4 = L6 = (1.5348, 55.66)
L5 = (1.6391, 23.25)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A16
    (6.772, 0.288, L1, 0.0, 4.40403e-01, -4.84282e-01, 4.15053e-01, -1.52367e-01, -4.6147e-03),
    (1.205, 0.436, None, 2.83986, 5.83114e-01, 6.00713e-01, -6.67438e+00, 1.90574e+01, -1.21594e+01),
    (0.0, 0.092, None),
    (1.634, 0.515, L2, 2.4791, 2.74129e-02, -3.75983e-01, 9.66005e-01, -1.92308e+00),
    (-1.547, 0.149, None, 0.0, -6.26256e-01, 8.49792e-01, -1.12126e+00, 4.11207e-01),
    (-9.053, 0.21, L3, 0.0, -1.60329e+00, 5.38048e-01, 4.19575e+00, -1.29396e+01, 1.33176e+01),
    (3.195, 0.105, None, 0.761528, -8.70183e-01, 1.37465e+00, -1.57055e+00, 8.56445e-01, -1.49455e-02),
    (-4.335, 0.782, L4, 0.0, 1.74741e-01, -8.87073e-02, 2.58502e-01, -1.8712e+00, 2.88222e+00, -1.4768e+00),
    (-0.632, 0.035, None, -2.32485, -2.68765e-01, 1.79338e-01, 1.00372e+00, -3.44653e+00, 5.02706e+00, -3.86363e+00, 1.30044e+00),
    (-1.991, 0.31, L5, 0.0, 1.36592e-01, 7.22718e-01, -1.89771e+00, 1.99535e+00, -1.31341e+00, 5.11826e-01, -8.3263e-02),
    (-3.546, 0.05, None, 0.0, 1.83882e-01, 3.28525e-01, -9.50716e-01, 9.08022e-01, -4.35087e-01, 1.05641e-01, -1.04117e-02),
    (1.778, 0.44, L6, 0.0, -2.39767e-01, -5.10307e-03, 2.89054e-03, 6.15432e-02, -4.75942e-02, 1.36563e-02, -1.45718e-03),
    (0.742, 0.5, None, -4.09446, -2.00244e-01, 1.09283e-01, -4.51186e-02, 9.70167e-03, -1.97692e-04, -2.96542e-04, 3.63276e-05),
    (0.0, 0.11, (1.5168, 64.2)),
    (0.0, 0.431, None),
]  # fmt: skip
ELEMENTS = {1: 0, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11}  # position of the first surface in ROWS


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


lens = build(ROWS, stop=3)
out = {"f": focal_length(lens)}
for number, first in ELEMENTS.items():
    out[f"f_element{number}"] = focal_length(build(ROWS[first : first + 2], stop=1))
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
out["ih"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
