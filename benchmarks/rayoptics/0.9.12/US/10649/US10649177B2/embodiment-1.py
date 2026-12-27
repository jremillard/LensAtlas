"""US10649177B2/embodiment-1: four-element miniature camera lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 34.4

L1 = L3 = (1.544, 56.0)
L2 = (1.661, 20.4)
L4 = (1.535, 56.1)
FILTER = (1.517, 64.2)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A16
    (0.0, -0.14, None),
    (1.08768, 0.491, L1, 0.365, -7.89e-02, -2.19e-01, 7.16e-01, -6.85e+00, 2.22e+01, -4.25e+01, 2.93e+01),
    (-4.95472, 0.048, None, -145, 2.95e-02, -1.31e+00, 4.65e+00, -1.56e+01, 3.07e+01, -3.3e+01, 1.56e+01),
    (-9.372, 0.25, L2, 11.9, 4.23e-01, -1.39e+00, 4.24e+00, -2.06e+01, 9.46e+01, -2.18e+02, 1.91e+02),
    (3.16985, 0.4, None, -18.2, 7.07e-01, -6.72e+00, 7.41e+01, -4.6e+02, 1.61e+03, -2.98e+03, 2.25e+03),
    (-1.70699, 0.633, L3, -39.1, -8.96e-01, 1.88e+00, -5.24e+00, 1.25e+01, -3.09e+01, 6.27e+01, -6.87e+01),
    (-0.74546, 0.093, None, -2.93, -8.29e-02, -2.19e+00, 1.16e+01, -2.98e+01, 4.26e+01, -3.12e+01, 9.1e+00),
    (8.83076, 0.364, L4, -2200, -6.82e-01, 1.02e+00, -8.44e-01, 4.95e-01, -1.99e-01, 4.59e-02, -4.27e-03),
    (0.81025, 0.3, None, -7.15, -3.75e-01, 4.24e-01, -3.48e-01, 1.78e-01, -5.61e-02, 9.88e-03, -7.17e-04),
    (0.0, 0.21, FILTER),
    (0.0, 0.366, None),
]  # fmt: skip


def build(rows, epd, angle):
    """The stop is the first surface."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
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


def focal_length(opm):
    return opm["analysis_results"]["parax_data"].fod.efl


lens = build(ROWS, 2.596 / 2.05, HALF_FIELD)
out = {"f": focal_length(lens)}
for number in range(1, 5):
    first = 2 * number - 1  # position in ROWS
    out[f"f_element{number}"] = focal_length(build(ROWS[first : first + 2], 0.1, 1.0))
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
out["ih"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
