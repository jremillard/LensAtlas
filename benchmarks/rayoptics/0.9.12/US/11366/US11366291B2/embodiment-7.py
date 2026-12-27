"""US11366291B2/embodiment-7: three-element miniature camera lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 35.6

L1 = L3 = (1.5444, 55.82)
L2 = (1.6449, 22.54)
FILTER = (1.5168, 64.17)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A20
    (0.0, 0.291, None),
    (1.054, 0.719, L1, 0.0016492, -7.2865e-02, -1.0388e+00, 2.3108e+01, -3.2246e+02, 2.2955e+03, -7.0914e+03, -5.7547e+03, 8.965e+04, -1.571e+05),
    (-2.618, 0.207, None, 10.52, -2.6278e-01, 2.5394e-01, -6.4896e+01, 1.085e+03, -9.7168e+03, 5.2514e+04, -1.7217e+05, 3.1565e+05, -2.4838e+05),
    (-0.751, 0.312, L2, -0.070612, 1.2435e-01, -2.9227e+00, 7.4115e+00, 2.1787e+02, -2.1975e+03, 1.1733e+04, -4.105e+04, 8.4503e+04, -7.4911e+04),
    (-3.639, 0.147, None, 0.86105, -3.2608e+00, 2.7396e+01, -1.967e+02, 1.1164e+03, -4.3927e+03, 1.1675e+04, -2.0034e+04, 1.9966e+04, -8.7339e+03),
    (0.498, 0.369, L3, -5.3717, 1.9916e-02, -4.0185e+00, 8.1233e+00, 1.7151e+01, -1.5591e+02, 4.8648e+02, -8.4505e+02, 7.9277e+02, -3.1269e+02),
    (0.64, 0.3, None, -1.5681, -7.1261e-01, -7.2927e-01, 4.747e+00, -9.1942e+00, 1.0099e+01, -6.8943e+00, 2.9035e+00, -6.9374e-01, 7.2092e-02),
    (0.0, 0.21, FILTER),
    (0.0, 0.205, None),
]  # fmt: skip


def build(rows, epd):
    """The stop is the first surface."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if i == 1:
            sm.set_stop()
        if shape:
            conic, *terms = shape
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
            )
    opm.update_model()
    return opm


lens = build(ROWS, 1.796 / 2.44)
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
print(json.dumps({"f": lens["analysis_results"]["parax_data"].fod.efl, "ih": abs(float(ray[-1][0][1]))}))
