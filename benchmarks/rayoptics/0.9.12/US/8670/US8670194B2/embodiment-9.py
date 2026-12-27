"""US8670194B2/embodiment-9: seven-element 14.3 mm f/2.48 wide-angle lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import Conic, EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 37.6271

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A10
    (16.5518, 0.5, (1.48749, 70.4)),
    (8.0633, 5.1633, None),
    (-58.3081, 0.5, (1.48749, 70.4)),
    (12.5648, 2.1065, (1.83481, 42.7)),
    (-44.7621, 0.8978, None),
    (0.0, 2.5, None),  # 6, stop
    (0.0, 2.6414, None),
    (-6.6206, 0.5, (1.78472, 25.7)),
    (-210.765, 2.5165, (1.772, 50.0)),
    (-7.5955, 1.9168, None, -0.119),
    (33.1892, 2.9546, (1.772, 50.0), 0.0, -5.59e-06, -1.27e-06, 2.7e-08, -1.75e-10),
    (-16.4888, 1.2, None, 0.0, 1.53e-04, -3.17e-06, 4.67e-08, -2.88e-10),
    (-22.2666, 0.7, (1.80359, 40.8), 0.0, 1.11e-04, -2.04e-06, 2.35e-08, -1.7e-10),
    (-99.9174, 14.802195, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=14.324 / 2.48)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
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

fld = osp["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(opm, fld, D_NM)
ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, D_NM)
fod = opm["analysis_results"]["parax_data"].fod
print(json.dumps({"f": fod.efl, "bf": fod.bfl, "ih": abs(float(ray[-1][0][1]))}))
