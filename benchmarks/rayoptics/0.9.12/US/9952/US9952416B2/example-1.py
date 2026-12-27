"""US9952416B2/example-1: fifteen-element wide-angle lens, f/1.41. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 45.685

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (80.982, 1.55, (1.48749, 70.23)),
    (31.093, 11.04, None),
    (70.066, 2.06, (1.497, 81.61)),
    (23.874, 20.9, None),
    (-44.198, 2.0, (1.58267, 46.42)),
    (-364.034, 0.41, None),
    (121.274, 10.0, (1.84666, 23.78)),
    (-143.318, 4.33, None),
    (53.195, 8.29, (1.6968, 55.53)),
    (-49.889, 1.51, (1.80518, 25.42)),
    (231.869, 5.78, None),
    (-45.268, 1.52, (1.69895, 30.13)),
    (46.454, 8.54, (1.497, 81.61)),
    (-77.694, 0.4, None),
    (90.149, 8.0, (1.84666, 23.78)),
    (-78.759, 1.2, None),
    (0.0, 6.06, None),  # 17: stop
    (29.688, 9.46, (1.497, 81.61)),
    (155.316, 0.4, None),
    (32.436, 9.37, (1.43875, 94.93)),
    (-61.296, 1.5, (1.64769, 33.79)),
    (31.26, 4.02, None),
    (-106.774, 1.5, (1.88202, 37.22)),
    (543.118, 4.81, None),
    (54.28, 12.5, (1.43875, 94.93)),
    (-30.008, 5.54, None),
    (-41.745, 2.0, (1.68893, 31.07)),
    (-130.259, 6.91, None),
    (0.0, 2.4, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # K, A4, A6, A8, A10
    3: (0.0, -5.731e-07, 7.04995e-10, -1.9707e-13, 2.503e-16),
    4: (-0.552, 0.0, 0.0, 0.0, 0.0),
    18: (0.0, 8.4121e-07, -6.2195e-10, 2.00464e-12, -4.10109e-17),
    19: (0.0, -2.3641e-07, -7.81928e-09, 9.23546e-12, -3.63943e-15),
    24: (0.0, 2.16711e-05, 2.40883e-08, 5.51538e-11, -1.85095e-13),
}

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=24.48 / 1.41)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == 17:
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
