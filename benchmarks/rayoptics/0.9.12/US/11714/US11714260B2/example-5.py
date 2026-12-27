"""US11714260B2/example-5: eleven-element wide-angle camera lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 41.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (264.891, 1.57, (1.51742, 52.4)),
    (15.736, 14.57, None),
    (29.703, 3.45, (1.90366, 31.3)),
    (-1467.268, 0.16, None),
    (51.003, 5.35, (1.804, 46.5)),
    (-22.603, 1.05, (1.64769, 33.8)),
    (43.603, 4.03, None),
    (0.0, 2.26, None),  # 8, stop
    (-281.459, 1.68, (1.72916, 54.7)),
    (-41.378, 1.14, None),
    (-17.748, 1.0, (1.85478, 24.8)),
    (27.023, 3.3, (1.497, 81.5)),
    (-78.691, 0.15, None),
    (63.292, 4.74, (1.91082, 35.3)),
    (-25.839, 0.15, None),
    (-44.636, 2.1, (1.5311, 55.9)),
    (-44.385, 2.0, None),
    (-91.245, 1.94, (1.6779, 55.3)),
    (-46.955, 10.3, None),
    (-23.866, 1.57, (1.51742, 52.4)),
    (-45.889, 10.5, None),
]

ASPHERES = {17: (0.0, 2.83931e-05, -5.17075e-08, 1.49551e-09, -1.23012e-11, 3.69169e-14)}  # K, A4 to A12


opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=24.6 / 1.85)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == 8:
        sm.set_stop()
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
        )
opm.update_model()

fod = opm["analysis_results"]["parax_data"].fod
fld = osp["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(opm, fld, D_NM)
ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, D_NM)
print(json.dumps({"f": fod.efl, "bf": fod.bfl, "ih": abs(float(ray[-1][0][1]))}))
