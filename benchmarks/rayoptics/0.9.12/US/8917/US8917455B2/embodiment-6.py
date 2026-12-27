"""US8917455B2/embodiment-6: seven-element 4.5 mm wide-angle lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import Conic, EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

D_NM = 587.5618
HALF_FIELD = 35.2835

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A10
    (-20.7452, 0.4261, (1.76802, 49.24), -375.93, -1.1548e-02, 2.04009e-03, -2.03463e-04, 9.13064e-06),
    (3.1798, 0.5199, (1.63387, 23.38), -4.767),
    (11.5413, 4.604, None, 19.716, -8.39462e-03, 8.7409e-04, -3.16644e-05, -9.08607e-06),
    (2.5653, 0.7836, (1.6935, 53.21), -5.335, 3.95944e-02, -2.26682e-04, 1.21738e-03, -2.20735e-05),
    (-9.5581, 0.1627, None, -1.433, 5.93078e-02, -5.72481e-03, -1.00605e-05, -4.2342e-04),
    (0.0, 0.1056, None),  # 6, stop
    (6.3829, 0.6523, (1.77377, 47.17), 0.827, 7.27634e-02, -2.04547e-02, 2.74787e-03, -2.76359e-03),
    (-16.9084, 0.3267, (1.84666, 23.78)),
    (2.6017, 0.557, None, 3.493, 2.51814e-02, -9.44244e-04, -9.17287e-03, -9.81182e-03),
    (-1663.5639, 0.3688, (1.58913, 61.14), 0.0, 2.01378e-02, 2.42834e-03, -6.6111e-04, -3.37042e-05),
    (9.0733, 1.247, None, 1.229, 2.32836e-02, 1.19434e-03, -5.32506e-05, -1.30308e-04),
    (-6.3464, 0.7403, (1.82114, 24.06), -0.983, 3.30959e-03, 1.23354e-04, 0.0, 0.0),
    (-4.0025, 2.2296, None, -1.651, -8.10707e-05, -7.42911e-05, 1.46926e-05, 0.0),
    (0.0, 0.3796, (1.51633, 64.14)),
    (0.0, 0.4, None),
]


def build(rows):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=4.521 / 3.76)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == 6:
            sm.set_stop()
        if shape:
            conic, *terms = shape
            sm.ifcs[sm.cur_surface].profile = (
                EvenPolynomial(r=radius, cc=conic, coefs=[0.0, *terms])  # starts with r^2
                if terms
                else Conic(r=radius, cc=conic)
            )
    opm.update_model()
    return opm


lens = build(ROWS)
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
try:
    ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
    height = abs(float(ray[-1][0][1]))
except TraceError:  # the chief ray is lost
    height = float("nan")
# Cut after surface 13, the last with power: the back focus with the plate taken out.
out = {
    "f": lens["analysis_results"]["parax_data"].fod.efl,
    "bf": build(ROWS[:13])["analysis_results"]["parax_data"].fod.bfl,
    "ih": height,
}
print(json.dumps(out))
