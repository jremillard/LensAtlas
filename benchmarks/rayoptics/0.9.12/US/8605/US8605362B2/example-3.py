"""US8605362B2/example-3: seventeen-element lens, f/4.7. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 39.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (86.5566, 1.6, (1.85026, 32.35)),
    (39.0403, 8.2, (1.49782, 82.51)),
    (-273.4518, 0.1, None),
    (33.7862, 4.8, (1.729157, 54.66)),
    (111.7851, 0.81, None),
    (114.8189, 1.0, (1.816, 46.62)),  # 6: asphere
    (10.7372, 5.676, None),
    (-53.6644, 0.8, (1.816, 46.62)),
    (36.5687, 0.2, None),
    (17.823, 4.0, (1.84666, 23.78)),
    (-53.3504, 0.342, None),
    (-43.0589, 1.0, (1.834807, 42.72)),
    (33.3093, 29.126, None),
    (0.0, 0.0, None),  # 14: stop
    (32.736, 0.8, (1.85026, 32.35)),
    (15.8207, 2.5, (1.59319, 67.9)),
    (-24.5965, 0.1, None),
    (22.9169, 2.5, (1.518601, 69.97)),
    (-20.0347, 0.8, (1.84666, 23.78)),
    (-37.9415, 0.801, None),
    (-31.8905, 0.8, (1.834807, 42.72)),
    (31.4348, 1.419, None),
    (-16.4154, 0.8, (1.834807, 42.72)),
    (39.1141, 1.8, (1.84666, 23.78)),
    (-18.0688, 17.93, None),
    (67.892, 4.0, (1.49782, 82.51)),
    (-20.3825, 4.416, None),
    (32.0419, 4.0, (1.49782, 82.51)),
    (-17.2951, 1.0, (1.85026, 32.35)),
    (-184.446, 27.465, None),
]

# surface 6: K, A4, A6, A8, A10
CONIC, TERMS = 12.3663, (-5.75816e-07, -3.00768e-10, -1.33166e-11, 2.80156e-14)

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=10.3 / 4.7)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == 14:
        sm.set_stop()
    if number == 6:
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=CONIC,
            coefs=[0.0, *TERMS],  # starts with r^2
        )
opm.update_model()

fod = opm["analysis_results"]["parax_data"].fod
fld = osp["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(opm, fld, D_NM)
ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, D_NM)
print(json.dumps({"f": fod.efl, "bf": fod.bfl, "ih": abs(float(ray[-1][0][1]))}))
