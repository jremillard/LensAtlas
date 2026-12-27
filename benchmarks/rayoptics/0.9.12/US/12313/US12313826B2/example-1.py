"""US12313826B2/example-1: 13-element 18.4 mm wide-angle lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

D_NM = 587.5618
HALF_FIELD = 50.3925

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A10
    (47.3402, 1.8, (1.84042, 43.34)),
    (25.8235, 4.0, None),
    (37.4875, 6.9, (1.6516, 58.54)),
    (363.4633, 0.1, None),
    (22.642, 1.3, (1.79668, 45.37)),
    (12.3983, 3.9, None),
    (31.6092, 1.15, (1.62731, 59.3)),
    (13.9537, 2.5, None),
    (45.7185, 1.0, (1.62041, 60.12)),
    (9.1338, 3.0, (1.59507, 35.51)),
    (15.1245, 1.0, None),
    (23.5684, 12.3, (1.69911, 27.83)),
    (-23.3878, 0.7, None),
    (0.0, 1.85, None),  # 14, stop
    (-38.6792, 4.0, (1.62588, 35.7)),
    (-13.6132, 1.2, (1.86074, 23.01)),
    (72.7558, 1.0, None),
    (78.2777, 3.4, (1.66755, 41.96)),
    (-15.394, 3.681, None),
    (-33.1936, 2.0, (1.5168, 64.12)),
    (-30.0403, 1.2, None, 0.0, 5.091e-05, 1.258e-07, -9.225e-10, 5.533e-12),
    (-26.8195, 5.0, (1.59319, 67.87)),
    (-13.5397, 1.8, (1.86074, 23.01)),
    (-16.6014, 37.76869, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=18.427 / 2.92)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == 14:
        sm.set_stop()
    if shape:
        conic, *terms = shape
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
        )
opm.update_model()

fld = osp["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(opm, fld, D_NM)
try:
    ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, D_NM)
    height = abs(float(ray[-1][0][1]))
except TraceError:  # the chief ray is lost
    height = float("nan")
fod = opm["analysis_results"]["parax_data"].fod
print(json.dumps({"f": fod.efl, "bf": fod.bfl, "ih": height}))
