"""US9753250B2/example-12: thirteen-element f/1.43 wide-angle lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 33.145
EPD = 36.0 / 1.43

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A8
    (80.03, 2.0, (1.48749, 70.23)),
    (24.79, 10.08, None),
    (11434.72, 1.5, (1.497, 81.54), 0.0, -7.05141e-06, 4.10562e-09),
    (69.506, 4.0, None, 0.0, -1.51948e-06, 1.38816e-09, 1.13645e-11),
    (1083.435, 5.28, (1.85135, 40.1)),
    (-45.28, 1.5, (1.51823, 58.9)),
    (-611.836, 12.99, None),
    (-30.701, 1.5, (1.6398, 34.46)),
    (-71.987, 0.2, None),
    (-606.938, 6.6, (1.72916, 54.68)),
    (-45.343, 0.2, None),
    (188.812, 7.15, (1.72916, 54.68)),
    (-59.131, 0.2, None),
    (71.464, 9.43, (1.497, 81.61)),
    (-42.688, 1.5, (1.85478, 24.8)),
    (-161.815, 1.0, None),
    (0.0, 4.0, None),
    (134.409, 1.5, (1.58313, 59.38), 0.0, -5.54541e-06),
    (26.958, 13.18, None, 0.0, -4.04947e-06, -4.34102e-09, -1.06011e-11),
    (65.232, 6.71, (1.72916, 54.68)),
    (-53.288, 1.27, None),
    (31.796, 2.0, (1.85478, 24.8)),
    (26.344, 13.14, None),
    (-33.487, 1.5, (1.85478, 24.8)),
    (-43.024, 13.06, None),
    (0.0, 2.5, (1.51633, 64.14)),
    (0.0, 1.0, None),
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

fld = osp["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(opm, fld, D_NM)
ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, D_NM)
out = {"f": opm["analysis_results"]["parax_data"].fod.efl, "ih": abs(float(ray[-1][0][1]))}
print(json.dumps(out))
