"""US9690073B2/embodiment-5: three-element f/2.46 lens, finite object. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618
EPD = 1.34 / 2.46
HALF_FIELD = 38.834

L = (1.535, 56.05)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A20
    (0.0, 0.102, None),
    (0.0, -0.08312, None),
    (0.49281, 0.2905, L, 0.0201824, 2.73779e-01, -1.74068e+01, 1.22816e+03, -3.35987e+04, 4.95528e+05, -3.90842e+06, 1.30544e+07, 0, 0),
    (1.06545, 0.21304, None, 9.55965, 9.36063e-01, 6.83878e+00, -9.31427e+02, 3.32362e+04, -5.79704e+05, 4.95867e+06, -1.6327e+07, 0, 0),
    (-0.96594, 0.2424, L, -44.102, -3.97557e+00, 2.79159e+01, 1.39349e+03, -5.27979e+04, 7.72144e+05, -5.01063e+06, 3.64087e+06, 1.14092e+08, -4.19185e+08),
    (-0.45709, 0.03527, None, -12.3809, -9.99887e+00, 1.81093e+02, -2.00026e+03, 1.50954e+04, -7.0687e+04, 1.84693e+05, -2.22351e+05, 3.64341e+04, 8.63213e+04),
    (16.05009, 0.29395, L, -15353.0, -2.47339e+00, 1.54556e+01, -5.09297e+01, 1.29379e+02, -2.55156e+02, 2.71245e+02, -6.02299e+01, -6.24963e+01, -2.79496e+00),
    (0.64146, 0.109, None, -6.45641, -2.76537e+00, 1.48443e+01, -6.18536e+01, 1.6743e+02, -2.67187e+02, 1.81948e+02, 9.99102e+01, -2.46729e+02, 1.15666e+02),
    (0.0, 0.21, None),
    (0.0, 0.237, None),
]  # fmt: skip


def build(rows, stop, epd, obj=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = obj
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if i == stop:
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


def focal_length(opm):
    return opm["analysis_results"]["parax_data"].fod.efl


out = {"f": focal_length(build(ROWS, 2, EPD, obj=600.0))}
for number, first in enumerate((2, 4, 6), start=1):  # position in ROWS
    out[f"f_element{number}"] = focal_length(build(ROWS[first : first + 2], 1, 0.1))
print(json.dumps(out))
