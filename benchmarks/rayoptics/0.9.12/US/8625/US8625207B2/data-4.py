"""US8625207B2/data-4: three-element miniature camera lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 39.0

L1 = L3 = (1.52559, 56.45)
L2 = (1.58393, 30.21)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A10
    (0.0, 0.24, None),
    (2.323, 0.94, L1, 1.373, -6.48922e-02, -7.14622e-02, -3.64287e-02, 6.17409e-02),
    (-1.684, 0.25, None, 0.0, -4.68358e-02, 2.92909e-02, 2.90073e-02, -8.75951e-03),
    (-0.771, 0.48, L2, -1.002, 4.06561e-01, -1.21298e-02, -2.79473e-02, 3.67448e-03),
    (-1.418, 0.71, None, -0.959, 2.538e-01, 6.85022e-02, -5.74446e-02, 1.1539e-02),
    (1.647, 0.66, L3, -5.072, -2.83124e-02, -1.16295e-02, 3.75786e-03, -3.02246e-04),
    (1.42, 0.5, None, -4.453, -2.25374e-02, -7.90523e-03, 2.0471e-03, -1.94628e-04),
    (0.0, 0.5, (1.51633, 64.14)),
    (0.0, 0.54, None),
]


def build(rows):
    """The stop is the first surface."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=3.47 / 2.8)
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
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
out = {
    "f": first_order(lens).efl,
    "bf": first_order(build(ROWS[:7])).bfl,  # cut after surface 7, the last with power
    "ih": abs(float(ray[-1][0][1])),
}
print(json.dumps(out))
