"""US11262530B2/example-2: camera lens with four elements and an aspheric plate. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 14.0

L1 = (1.544, 55.86)
L2 = PLATE = (1.65, 21.54)
L3 = L4 = (1.535, 55.66)
FILTER = (1.517, 64.2)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A16
    (0.0, -0.5767, None),
    (2.7151, 0.9046, L1, 0.0, -3.449959e-03, -4.656948e-04, -4.701318e-04, 0.0, 0.0, 0.0, 0.0),
    (8.0972, 0.08, None, 0.0, -1.296672e-02, 1.892955e-03, -1.969583e-04, -2.815283e-05, 1.425558e-06, 0.0, 0.0),
    (21.232, 0.3519, L2, 0.0, -7.811511e-03, 5.955009e-03, -7.384022e-04, 0.0, 0.0, 0.0, 0.0),
    (5.6664, 0.4035, None, -6.1, 2.136514e-04, 2.895464e-03, -9.041529e-05, 6.102173e-06, 2.836449e-06, 0.0, 0.0),
    (8.7547, 0.9331, L3, 0.0, -1.133403e-02, -5.16909e-03, 6.881001e-03, -3.95493e-03, 1.606323e-03, -3.585033e-04, 3.083024e-05),
    (-250.0, 0.9944, None, 0.0, -1.04889e-02, -5.220221e-05, 1.615051e-03, -1.016523e-03, 1.243594e-04, -1.001792e-08, 0.0),
    (0.0, 0.8161, PLATE, 0.0, -2.306851e-02, 1.675491e-02, -4.776549e-03, -4.059341e-03, 3.372597e-03, -1.454847e-03, 2.42122e-04),
    (0.0, 0.5567, None, 0.0, -7.064492e-02, 6.574254e-02, -3.929374e-02, 1.921431e-02, -9.097633e-03, 2.589834e-03, -2.866331e-04),
    (3.6258, 0.5, L4, 0.0, -2.295393e-01, 9.685049e-02, -1.251478e-02, -8.287726e-03, 1.175042e-03, 1.148805e-03, -2.672647e-04),
    (2.3, 0.5, None, -9.0, -1.072794e-01, 4.596451e-02, -1.607162e-03, -1.044181e-02, 5.411458e-03, -1.127756e-03, 8.677205e-05),
    (0.0, 0.21, FILTER),
    (0.0, 3.6952, None),
]  # fmt: skip


def build(rows, epd):
    """The stop is the first surface."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if i == 1:
            sm.set_stop()
        if shape:
            conic, *terms = shape
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
            )
    opm.update_model()
    return opm


lens = build(ROWS, 10.36 / 2.8)
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
print(json.dumps({"f": lens["analysis_results"]["parax_data"].fod.efl, "ih": abs(float(ray[-1][0][1]))}))
