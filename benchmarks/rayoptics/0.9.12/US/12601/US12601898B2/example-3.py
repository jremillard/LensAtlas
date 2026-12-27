"""US12601898B2/example-3: fourteen-element lens, f/6.49. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 11.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (47.8459, 1.6901, (1.91082, 35.25)),
    (118.7353, 0.241, None),
    (20.807, 3.1975, (1.497, 81.54)),
    (143.8807, 1.1299, None),
    (-58.5372, 1.1918, (1.744, 44.9)),
    (63.8317, 2.5103, (1.61772, 49.81)),
    (-48.7631, 0.9732, None),
    (36.1443, 1.5576, (1.91082, 35.25)),
    (12.5191, 2.9269, (1.497, 81.54)),
    (161.853, 1.1838, None),
    (0.0, 1.1838, None),  # 11: stop
    (32.6928, 3.9614, (1.58267, 46.61)),
    (-145.3491, 0.7893, (1.72916, 54.67)),
    (21.1745, 5.6462, None),
    (-36.1318, 1.407, (2.0033, 28.32)),
    (-14.1613, 1.1915, (1.816, 46.55)),
    (33.4598, 2.1918, None),
    (27.9021, 2.9994, (1.57957, 53.74)),
    (-18.1158, 1.1837, (1.717, 47.92)),
    (2482.915, 9.3643, None),
    (62.7554, 3.6648, (1.77047, 29.74)),
    (-47.5902, 13.2688, None),
    (-22.6381, 1.1042, (1.94595, 17.98)),
    (-48.726, 22.314, None),
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 0.030512, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=106.55 / 6.49)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == 11:
        sm.set_stop()
opm.update_model()

fld = osp["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(opm, fld, D_NM)
ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, D_NM)
out = {"f": opm["analysis_results"]["parax_data"].fod.efl, "ih": abs(float(ray[-1][0][1]))}
print(json.dumps(out))
