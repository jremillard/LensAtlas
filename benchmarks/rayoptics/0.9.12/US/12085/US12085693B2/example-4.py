"""US12085693B2/example-4: six-element wide-angle lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import Conic, EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 82.5

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A12
    (5.1947, 0.2735, (1.54, 55.9), 6.9583),  # conic
    (0.8764, 0.4964, None, -0.5518, 6.4486e-03, 8.5476e-02, 0, 0, 0),
    (2.564, 0.2071, (1.55, 56.1), 6.7437, -5.7288e-01, 3.8785e-01, -3.8428e-02, -1.8778e-01, -4.8017e-19),
    (1.3513, 0.2094, None, 4.2689, -2.2557e-01, 1.3383e+00, -2.0807e+00, 9.355e+00, -2.9518e-20),
    (-10.9468, 1.0098, (1.81, 46.6)),
    (-1.3288, -0.0725, None),
    (0.0, 0.0945, None),  # stop
    (1.2811, 0.4996, (1.55, 56.1), -1.22, 3.8657e-02, -7.6026e-02, 4.2342e-01, -7.2253e-01, -3.0234e-20),
    (-1.144, 0.022, None, 0.2541, -8.3376e-02, 9.5725e-01, -1.4862e+00, 1.0355e+00, -2.9838e-20),
    (-1.8536, 0.2149, (1.67, 20.4), -30.9966, -1.8455e-01, 5.7499e-01, -2.4403e+00, 3.292e+00, -2.9991e-20),
    (1.8427, 0.1422, None, 2.3453, 3.422e-01, -9.3028e-03, -1.5429e+00, 1.9658e+00, -2.9318e-20),
    (1.3189, 0.3282, (1.55, 56.1), -13.3112, -2.9788e-01, 3.4869e-01, 4.7714e-02, -4.8604e-01, -3.6599e-20),
    (2.0355, 0.1786, None, -21.3745, -3.9058e-01, 2.4138e-01, -6.3265e-02, -3.5567e-02, -5.7854e-20),
    (0.0, 0.21, (1.52, 64.2)),
    (0.0, 0.5449, None),
]  # fmt: skip


def build(rows, stop, angle=1.0):
    """F/4 (not given in the table); `stop` is the position in `rows`, from 1."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=0.93 / 4)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=angle > 45
    )
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == stop:
            sm.set_stop()
        if len(shape) == 1:
            sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=shape[0])
        elif shape:
            conic, *terms = shape
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    return opm["analysis_results"]["parax_data"].fod.efl


lens = build(ROWS, 7, HALF_FIELD)
out = {"f": focal_length(lens)}
for element, first in enumerate((1, 3, 5, 8, 10, 12), start=1):
    out[f"f_element{element}"] = focal_length(build(ROWS[first - 1 : first + 1], 1))
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
out["ih"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
