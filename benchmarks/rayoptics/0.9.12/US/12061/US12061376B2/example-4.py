"""US12061376B2/example-4: twelve-element f/1.47 camera lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 24.0651
EPD = 51.0 / 1.47

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A10
    (73.4737, 8.4631, (1.94595, 18.0)),
    (358.7117, 0.2, None),
    (197.7756, 1.5, (1.48749, 70.4)),
    (26.3321, 25.4184, None),
    (-27.8556, 3.9866, (1.80998, 40.9), 0.0, 2.11365e-05, -1.07669e-08, -1.28093e-11, 2.06627e-14),
    (-45.2786, 0.2, None, 0.0, 2.14007e-05, -8.32835e-09, -1.37409e-11, 1.42535e-14),
    (142.5003, 1.5, (1.8061, 33.3)),
    (46.1149, 13.897, (1.497, 81.6)),
    (-51.1811, 0.2, None),
    (106.3792, 11.6861, (1.8042, 46.5)),
    (-61.1209, 0.2, None),
    (459.0307, 8.0301, (1.8042, 46.5)),
    (-58.377, 1.0, (1.72825, 28.3)),
    (35.7948, 1.4413, None),
    (44.5054, 9.606, (1.72916, 54.7)),
    (-95.3391, 1.0, None),
    (0.0, 1.5, None),
    (59.4343, 2.0771, (1.68948, 31.0), 0.0, -6.10967e-06, 1.04431e-08, -2.68757e-11, 2.51332e-14),
    (22.2511, 18.9488, None, 0.0, -6.72047e-06, 3.20264e-09, -2.3314e-11, -6.19077e-14),
    (1728.2052, 5.1523, (1.94595, 18.0)),
    (-47.9003, 9.3432, None),
    (-33.7163, 2.0, (1.80998, 40.9), 0.0, 1.72156e-05, 4.25337e-09, -7.2122e-12, 4.76474e-15),
    (-81.7996, 15.24, None, 0.0, 8.65688e-06, -3.14887e-09),
    (0.0, 1.41, (1.5168, 64.2)),
    (0.0, 0.998296, None),
]  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for i, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if i == 17:
        sm.set_stop()
    if shape:
        conic, *terms = shape
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
        )
opm.update_model()

fod = opm["analysis_results"]["parax_data"].fod
fld = osp["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(opm, fld, D_NM)
ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, D_NM)
out = {"f": fod.efl, "bf": fod.bfl, "ih": abs(float(ray[-1][0][1]))}
print(json.dumps(out))
