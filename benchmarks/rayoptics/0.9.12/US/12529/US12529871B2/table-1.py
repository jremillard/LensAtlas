"""US12529871B2/table-1: seven-element wide-angle lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 56.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (20.993, 1.001, (1.88, 39.2)),
    (5.416, 6.301, None),
    (-7.424, 4.734, (1.72, 43.7)),
    (-11.175, 0.084, None),
    (19.938, 2.406, (1.9, 31.3)),
    (-60.003, 1.925, None),
    (0.0, 1.522, None),  # stop
    (17.175, 3.094, (1.62, 63.4)),
    (-72.239, 0.101, None),
    (10.031, 2.468, (1.59, 68.5)),
    (-16.764, 0.69, (1.92, 18.9)),
    (10.443, 1.398, None),
    (12.017, 2.761, (1.81, 40.9)),
    (-42.544, 0.692, None),
    (0.0, 1.0, (1.52, 64.2)),
    (0.0, 4.822, None),
]

ASPHERES = {  # K, A4 to A12
    13: (-6.78, 3.859e-04, -1.373e-05, 1.089e-06, -5.183e-08, 9.481e-10),
    14: (21.696, 3.011e-04, -6.031e-06, 7.308e-07, -3.363e-08, 5.547e-10),
}

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=4.751 / 2)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == 7:
        sm.set_stop()
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
        )
opm.update_model()

fld = osp["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(opm, fld, D_NM)
ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, D_NM)
out = {"f": opm["analysis_results"]["parax_data"].fod.efl, "ih": abs(float(ray[-1][0][1]))}
print(json.dumps(out))
