"""US8941933B2/embodiment-3: four-element miniature camera lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A16
    (0.0, -0.069, None),  # stop
    (0.611, 0.289, (1.544, 55.9), 0.36217, -2.979e-01, 0, -5.213e+00, 0, 6.6251e+01, 0, -5.7948e+02, 0, -1.6682e+01, 0, -6.7329e+01, 0, -1.6948e+02),
    (5.206, 0.162, None, -89.661, -7.8011e-01, 0, -1.6406e+01, 0, 1.7737e+02, 0, -1.3188e+03, 0, -3.8414e+01, 0, -2.0392e+02, 0, -4.8574e+02),
    (-1.032, 0.19, (1.64, 23.3), -71.284, -1.2439e+01, 0, 2.0305e+02, 0, -2.7197e+03, 0, 2.13e+04, 0, -7.1868e+04, 0, -1.2992e+02, 0, -2.2742e+02),
    (7.143, 0.049, None, -3.7749, -4.9102e+00, 0, 3.2751e+01, 0, -1.7484e+02, 0, 1.0292e+03, 0, -2.069e+03, 0, -5.4423e-01, 0, 4.7398e+01),
    (3.499, 0.278, (1.535, 55.7), -13.094, 2.5313e+00, -6.3514e-02, -9.5235e+01, 8.6324e+00, 1.5624e+03, -3.3112e+01, -1.5957e+04, -2.1433e+02, 9.5165e+04, 7.5591e+02, -3.0279e+05, 5.6855e+03, 3.841e+05),
    (-0.891, 0.025, None, -34.395, -2.2225e+00, 9.2833e-01, 2.9664e+01, 2.4825e+00, -1.8263e+02, -1.0436e+00, 4.9381e+02, -5.1067e+00, -6.5131e+02, -1.8647e+01, 3.3213e+02, -9.9302e+00, 1.0331e+02),
    (0.6, 0.2, (1.544, 55.9), -1.3151, -7.1552e+00, -1.064e+00, 3.2872e+01, 3.8583e-01, -7.1978e+01, 1.7382e+00, 1.9622e+01, 3.5653e+00, 1.7004e+02, 2.2482e+00, -1.9781e+02, -9.2974e+00, 1.3075e+01),
    (0.375, 0.589, None, -4.1135, -3.5321e+00, 3.8674e-01, 1.4095e+01, -6.2086e-01, -4.585e+01, -5.1237e-01, 1.0311e+02, 8.4946e-01, -1.5343e+02, 1.9711e+00, 1.2996e+02, -1.2703e+00, -4.4791e+01),
]  # fmt: skip


def focal_length(rows, stop):
    """`stop` is the position in `rows`, from 1."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=1.46 / 2.43)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == stop:
            sm.set_stop()
        if shape:
            conic, *terms = shape
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius, cc=conic, coefs=[0.0, 0.0, 0.0, *terms]  # starts with r^1
            )
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod.efl


out = {"f": focal_length(ROWS, 1)}
for element, front in enumerate((2, 4, 6, 8), start=1):
    radius, thickness, _, *shape = ROWS[front]  # the rear surface, with air behind it
    alone = [ROWS[front - 1], (radius, thickness, None, *shape)]
    out[f"f_element{element}"] = focal_length(alone, 1)
print(json.dumps(out))
