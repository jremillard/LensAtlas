"""US11320630B2/example-4: three-element infrared lens at 10 um. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

NM = 10000.0
HALF_FIELD = 66.0
EPD = 3.948 / 1.0185

ROWS = [  # radius (0 is flat), thickness, index at 10 um, then K and A4 to A12
    (20.05, 3.0, 2.585),
    (8.741, 6.306, None, 0.0, 1.29912e-04, -4e-06, 1.64946e-07, -2.56654e-09, -6.45713e-24),
    (-19.673, 3.4, 2.585),
    (-18.101, 5.572, None, 0.0, 1.4586e-04, 1.6e-05, -1e-06, 2.42182e-08),
    (0.0, 0.392, None),
    (15.832, 6.08, 2.585, 0.0, 4.5e-05, 4e-06),
    (-25.806, 5.5, None, 0.0, 2.84459e-04, 6e-06, -1.57157e-07, 8.96003e-09),
    (0.0, 1.0, 4.0031),
    (0.0, 0.85, None),
]  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
osp["wvls"] = WvlSpec([(NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for i, (radius, thickness, index, *shape) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, index] if index else [radius, thickness])
    if i == 5:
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
fld.aim_info = trace.aim_chief_ray(opm, fld, NM)
ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, NM)
out = {"f": opm["analysis_results"]["parax_data"].fod.efl, "ih": abs(float(ray[-1][0][1]))}
print(json.dumps(out))
