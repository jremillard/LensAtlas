"""US11899278B2/example-2: 13-element 131 mm f/1.85 telephoto. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A10
    (58.892, 7.9909, (1.61997, 63.88)),
    (107.622, 0.4, None),
    (47.657, 13.5, (1.437, 95.1)),
    (211.563, 1.0, None),
    (156.897, 2.5, (1.673, 38.26)),
    (35.791, 2.075729657, None),
    (39.725, 10.29014461, (1.61997, 63.88)),
    (127.161, 0.5, None),
    (77.395, 5.7859, (1.58313, 59.38), 0.0, -1.762104e-06, -3.056544e-10, 1.29602e-13, 6.42518e-17),
    (394.59, 2.0, None),
    (137.766, 3.423, (1.94595, 17.98)),
    (0.0, 1.9, (1.673, 38.26)),
    (35.702, 4.1817, None),
    (92.537, 1.6, (1.64769, 33.84)),
    (57.085, 17.994, None),
    (0.0, 16.3845, None),  # 16, stop
    (115.346, 1.25, (1.8, 29.84)),
    (46.222, 5.5, (1.72916, 54.67)),
    (-143.73, 5.0873, None),
    (-176.222, 10.0, (1.7495, 35.33)),
    (-35.941, 1.29, (1.51742, 52.15)),
    (-899.444, 5.0, None),
    (-66.014, 1.28, (1.6968, 55.46)),
    (-439.292, 18.05, None),
    (0.0, 2.5, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=130.967 / 1.85)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=9.38, flds=[0.0, 9.38])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == 16:
        sm.set_stop()
    if shape:
        conic, *terms = shape
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
opm.update_model()

fld = osp["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(opm, fld, D_NM)
ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, D_NM)
out = {"f": opm["analysis_results"]["parax_data"].fod.efl, "ih": abs(float(ray[-1][0][1]))}
print(json.dumps(out))
