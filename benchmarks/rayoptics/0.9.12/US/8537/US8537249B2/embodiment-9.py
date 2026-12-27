"""US8537249B2/embodiment-9: fourteen-element camera lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 13.4054
EPD = 46.351 / 4.12

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A10
    (79.7582, 4.0102, (1.48749, 70.4)),
    (-356.4749, 0.15, None),
    (51.686, 1.0, (1.85026, 32.3)),
    (35.0641, 5.0, (1.497, 81.6)),
    (164.3304, 1.1384, None),
    (-1539.9253, 0.8, (1.8061, 33.3)),
    (12.4226, 2.104, (1.94595, 18.0)),
    (24.2351, 1.4039, None),
    (-29.7929, 0.7, (1.8042, 46.5)),
    (5547.2637, 12.9709, None),
    (16.9718, 3.9388, (1.73077, 40.5), 0.0, -2.43371e-05, -5.28356e-08, -1.80635e-09, -1.88606e-11),
    (200.1884, 1.5716, None, 0.0, -3.44912e-06, 4.36943e-08, -4.32791e-09, -6.52259e-13),
    (0.0, 1.5, None),
    (30.8063, 0.8, (1.90366, 31.3)),
    (11.4236, 3.9466, (1.48749, 70.4)),
    (42.0974, 1.6, None),
    (20.9896, 5.0, (1.58913, 61.3), 0.0, -3.15749e-05, 1.11709e-07, -2.33213e-09, 2.11566e-11),
    (-20.1299, 0.7, (1.76182, 26.6)),
    (-30.6907, 3.5497, None),
    (36.9111, 0.7, (1.7725, 49.6)),
    (17.4622, 21.3847, None),
    (-21.1009, 0.8, (1.8042, 46.5)),
    (157.4096, 1.5, None),
    (49.2276, 3.6799, (1.84666, 23.8)),
    (-59.9495, 15.050846, None),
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
    if i == 13:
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
