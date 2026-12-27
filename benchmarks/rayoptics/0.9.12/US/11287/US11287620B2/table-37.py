"""US11287620B2/table-37: twenty-element camera lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 16.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (128.481, 5.0, (1.48749, 70.2)),
    (-775.463, 0.2, None),
    (110.744, 1.5, (1.68376, 37.6)),
    (56.778, 7.4, (1.497, 81.6)),
    (644.825, 2.95, None),
    (89.5, 1.2, (1.8919, 37.1)),
    (39.0, 6.5, (1.6968, 55.5)),
    (-368.248, 2.0, None),
    (-237.67, 1.2, (1.7725, 49.6)),
    (27.086, 2.0, None),
    (28.096, 2.0, (1.84666, 23.8)),
    (46.99, 16.46, None),
    (-99.422, 1.2, (1.618, 63.4)),
    (41.496, 3.1, (1.8, 29.9)),
    (483.673, 2.32, None),
    (-46.483, 1.2, (1.6516, 58.5)),
    (-1336.266, 29.047, None),
    (0.0, 1.0, None),  # 18: stop
    (69.313, 4.307, (1.734, 51.5)),
    (-98.42, 0.2, None),
    (58.658, 5.891, (1.497, 81.6)),
    (-48.637, 1.2, (2.001, 29.1)),
    (-871.247, 4.818, None),
    (49.679, 4.1, (1.51742, 52.4)),
    (-75.433, 1.0, (1.90043, 37.4)),
    (93.084, 1.5, None),
    (56.247, 4.5, (1.58313, 59.4)),
    (-68.418, 15.173, None),  # 28: asphere
    (245.133, 2.3, (1.85478, 24.8)),
    (-40.455, 1.0, (1.804, 46.5)),
    (31.872, 8.068, None),
    (45.43, 4.63, (1.57099, 50.8)),
    (-45.816, 3.344, None),
    (-25.003, 1.2, (1.883, 40.8)),
    (-97.584, 36.884, None),
    (0.0, 1.5, (1.51633, 64.1)),
    (0.0, 0.994252, None),
]

A4, A6 = 2.088e-06, -1.121e-09  # surface 28, K = 0


def build(table):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=72.1 / 4.4)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == 18:
            sm.set_stop()
        if number == 28:
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius, cc=0.0, coefs=[0.0, A4, A6]  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {"f": first_order(lens).efl}
# Without the plate after surface 35, the paraxial focus is the back focus in air.
out["bf"] = first_order(build(ROWS[:35])).bfl
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
out["ih"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
