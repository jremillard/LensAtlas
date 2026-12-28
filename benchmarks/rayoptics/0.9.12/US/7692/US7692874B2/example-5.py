"""US7692874B2/example-5: three-element wide-angle lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 37.3
EPD = 3.71 / 2.8

L1 = L3 = (1.53071, 55.69)
L2 = (1.63493, 23.9)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A10
    (0.0, 0.2, None),
    (3.324, 1.01, L1, -5.092, -5.50591e-02, -5.09238e-02, -7.58536e-02),
    (-1.674, 0.54, None, -0.576, -8.24414e-02, -4.45512e-02, 5.35929e-02, -3.84535e-02),
    (-0.757, 0.66, L2, -1.012, 1.68277e-01, 1.10237e-01, -6.94271e-02, 1.40257e-02),
    (-1.327, 0.3, None, -0.99, 1.04031e-01, 5.26561e-02, -1.30418e-02),
    (3.358, 1.5, L3, -17.986, 1.55583e-02, -3.08028e-02, 1.16072e-02, -1.74421e-03),
    (2.819, 0.49, None, -11.416, 1.13495e-03, -9.12222e-03, 1.80868e-03, -1.45708e-04),
    (0.0, 0.55, (1.51633, 64.14)),
    (0.0, 0.3, None),
]  # fmt: skip


def build(rows):
    """The stop is the first surface."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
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
out = {"f": first_order(lens).efl}
# Cut after surface 7: the back focus in air, without the plate.
out["bf"] = first_order(build(ROWS[:7])).bfl
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
out["ih"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
