"""US12455431B2/example-4: nine-element wide-angle lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 51.417
EPD = 6.3 / 2.88

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A14
    (10.242, 0.4, (1.883, 40.8)),
    (3.541, 3.65, None),
    (-13.689, 0.35, (1.497, 81.6)),
    (6.727, 1.82, (1.95375, 32.3)),
    (-21.979, 0.8, None),
    (0.0, 0.82, None),
    (6.613, 2.38, (1.59201, 67.0), 0.0, -7.20609e-04, 2.51245e-04, -1.65099e-04, 3.41574e-05, -3.88816e-06),
    (-5.869, 0.1, None, 0.0, -1.05929e-02, 1.69234e-03, -1.53149e-04),
    (-5.405, 0.35, (1.80809, 22.8)),
    (19.222, 0.4, None),
    (10.211, 1.08, (1.85135, 40.1), 0.0, -8.68169e-03, 6.06804e-04, 3.27045e-05, -3.01469e-06),
    (-15.94, 2.09, None, 0.0, -1.27865e-03, -2.01475e-04, 7.66873e-05, -2.42045e-06),
    (-16.67, 0.4, (1.6398, 34.5)),
    (15.775, 1.1, (1.497, 81.6)),
    (34.716, 1.98, None),
    (38.126, 1.91, (1.6707, 19.3), 0.0, 1.48847e-03, -2.07594e-04, 1.309e-05, -4.07412e-07, 6.30006e-09, -3.93673e-11),
    (-22.882, 0.5, None, 0.0, 2.87532e-03, -2.51549e-04, 1.12199e-05, -2.36244e-07, 1.86665e-09),
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.71, None),
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 1.2, None),
]  # fmt: skip


def build(rows):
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
        if i == 6:
            sm.set_stop()
        if shape:
            conic, *terms = shape
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {"f": first_order(lens).efl}
# Cut after surface 17: the back focus in air, without the plates.
out["bf"] = first_order(build(ROWS[:17])).bfl
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
out["ih"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
