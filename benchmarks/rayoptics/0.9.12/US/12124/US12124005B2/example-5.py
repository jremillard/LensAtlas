"""US12124005B2/example-5: five-element 6.38 mm f/2.4 miniature tele lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

D_NM = 587.5618
HALF_FIELD = 19.5

A = (1.544, 56.44)
B = (1.671, 19.24)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A20
    (0.0, -0.7666, None),  # 1, stop
    (1.4056, 1.0133, A, -0.1108557, -1.712619e-01, 8.890021e-01, -2.646074e+00, 4.786277e+00, -5.479756e+00,
     3.993536e+00, -1.799029e+00, 4.574331e-01, -5.031718e-02),
    (14.3508, 0.139, None, 0.0, -1.288577e-01, 6.424998e-01, -1.742375e+00, 3.066162e+00, -3.577621e+00,
     2.75311e+00, -1.340332e+00, 3.725781e-01, -4.495127e-02),
    (3.6592, 0.205, B, 7.11571, -5.089155e-01, 3.222356e+00, -1.322832e+01, 3.602922e+01, -6.455097e+01,
     7.528132e+01, -5.487783e+01, 2.264992e+01, -4.035672e+00),
    (1.6865, 0.2998, None, 2.633192, -1.257175e+00, 1.449388e+01, -1.030947e+02, 4.622265e+02, -1.328616e+03,
     2.447942e+03, -2.794155e+03, 1.800003e+03, -5.006229e+02),
    (5.0353, 0.222, (1.535, 55.69), 19.97491, 3.28861e-01, -2.864228e+00, 1.828733e+01, -6.572087e+01,
     1.345571e+02, -1.356144e+02, 1.697635e+01, 8.26818e+01, -4.991911e+01),
    (2.683, 1.5863, None, 0.6187389, 3.667186e-01, -4.684671e+00, 4.962435e+01, -3.038115e+02, 1.142452e+03,
     -2.676384e+03, 3.80942e+03, -3.015192e+03, 1.018761e+03),
    (-3.77, 0.25, A, 4.478431, -1.359776e-01, -4.762846e-02, 1.872984e-01, 8.653392e-02, -9.141336e-01,
     1.46781e+00, -1.112846e+00, 4.153988e-01, -6.086244e-02),
    (15.7578, 0.08, None, 25.0, -6.95285e-02, -2.189334e-01, 5.797964e-01, -8.460341e-01, 7.902927e-01,
     -4.764257e-01, 1.77733e-01, -3.721955e-02, 3.341579e-03),
    (-9.1695, 0.6446, B, -10.01709, 1.989956e-04, -3.351401e-02, 6.414583e-03, 4.67596e-02, -5.644268e-02,
     3.086132e-02, -9.054955e-03, 1.376893e-03, -8.528713e-05),
    (-4.428, 0.2833, None, -5.514674, -7.147303e-02, 7.449266e-02, -7.702855e-02, 5.399485e-02, -2.250085e-02,
     4.949107e-03, -2.99196e-04, -7.440632e-05, 1.032679e-05),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.4182, None),
]  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=6.38 / 2.4)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == 1:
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
print(json.dumps({"f": opm["analysis_results"]["parax_data"].fod.efl, "ih": height}))
