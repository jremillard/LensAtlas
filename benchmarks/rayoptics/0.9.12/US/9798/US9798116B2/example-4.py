"""US9798116B2/example-4: five-element miniature camera lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 36.0

L1 = (1.544, 55.57)
L2 = (1.639, 23.23)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A16
    (0.0, -0.286, None),  # stop
    (1.65, 0.521, L1, 0, 3.354e-03, 3.47e-02, -5.526e-02, -3.851e-03, 9.69e-02, -7.427e-02, 0),
    (7.066, 0.111, None, -7.475, -7.819e-02, 1.081e-01, -8.402e-02, -1.685e-02, 4.309e-02, -3.524e-02, 0),
    (2.822, 0.231, L2, -20.94, -1.256e-01, 1.128e-01, 1.636e-02, -1.433e-01, 4.47e-02, 2.068e-02, 0),
    (1.779, 0.458, None, -8.011, -4.335e-03, 2.455e-02, 1.38e-01, -2.363e-01, 1.597e-01, -2.579e-02, 0),
    (-17.526, 0.398, L1, 0, -1.037e-01, -3.601e-02, 4.126e-02, -3.437e-03, 2.051e-02, 6.025e-02, -4.566e-02),
    (-2.62, 0.43, None, 3.556, -2.577e-02, -4.613e-02, 3.264e-02, 4.496e-02, -2.869e-03, 1.378e-03, 0),
    (-0.804, 0.266, L2, -4.025, -8.271e-02, -1.035e-02, 1.207e-01, -4.711e-02, -7.559e-03, 3.198e-03, 6.086e-04),
    (-1.18, 0.02, None, -0.724, 1.085e-01, -3.412e-02, 2.249e-02, 9.528e-03, -3.216e-03, -2.665e-03, 7.748e-04),
    (0.0, 0.2, (1.535, 55.66), 0, -3.606e-03, -1.727e-03, 2.75e-04, 0, 0, 0, 0),
    (0.0, 0.02, None, 0, -2.031e-04, 6.968e-04, -2.901e-04, 0, 0, 0, 0),
    (1.792, 1.159, L1, -18.39, -1.157e-01, 6.678e-02, -4.187e-02, 2.106e-02, -5.887e-03, 8.236e-04, -4.567e-05),
    (1.864, 0.54, None, -8.627, -4.818e-02, 1.854e-02, -7.614e-03, 2.17e-03, -3.844e-04, 3.819e-05, -1.593e-06),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.535, None),
]  # fmt: skip


def build(rows, angle):
    """The stop is the first surface."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=4.16 / 2.2)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == 1:
            sm.set_stop()
        if shape:
            conic, *terms = shape
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, HALF_FIELD)
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
out = {
    "f": first_order(lens).efl,
    # Without the plate, the paraxial focus is the back focus in air.
    "bf": first_order(build(ROWS[:13], 1.0)).bfl,
    "ih": abs(float(ray[-1][0][1])),
}
print(json.dumps(out))
