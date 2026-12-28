"""US11846756B2/embodiment-5: six-element miniature lens, all aspheric. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 43.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.04, None),  # stop
    (1.9326, 0.495, (1.55, 51.1)),
    (-120.0, 0.0723, None),
    (-20.5603, 0.3794, (1.55, 55.5)),
    (-7.2664, 0.03, None),
    (10.8835, 0.25, (1.66, 20.4)),
    (3.17, 0.2907, None),
    (20.1885, 0.4285, (1.61, 28.4)),
    (6.4794, 0.3024, None),
    (2.3184, 0.5359, (1.56, 42.7)),
    (-3.7098, 0.4174, None),
    (-5.6196, 0.3138, (1.54, 56.1)),
    (1.6791, 0.1579, None),
    (0.0, 0.11, (1.52, 64.2)),
    (0.0, 0.6, None),
]

ASPHERES = {  # K, then A4 to A20
    2: (-0.6309, -4.552e-02, -4.3748e-03, -1.5183e-01, 1.9069e-01, -1.7732e-01, 8.3765e-02),
    3: (99.0, -2.0018e-01, 2.0543e-01, -1.2823e-01, 5.7296e-02, -1.5551e-02),
    4: (-61.307, -1.7357e-01, 4.1451e-01, -3.351e-01, 2.4189e-01, -1.3967e-01),
    5: (-13.8306, -6.2061e-01, 2.9842e+00, -1.0319e+01, 2.3655e+01, -3.5569e+01, 3.3499e+01, -1.7862e+01, 4.096e+00),
    6: (95.1124, -6.1138e-01, 2.7204e+00, -9.8353e+00, 2.3162e+01, -3.5085e+01, 3.3294e+01, -1.7935e+01, 4.1728e+00),
    7: (5.83, -1.585e-01, 5.2343e-01, -1.6568e+00, 3.3143e+00, -4.0431e+00, 3.0377e+00, -1.312e+00, 2.6269e-01),
    8: (-44.1994, -2.6874e-01, 8.6842e-01, -3.1632e+00, 9.0909e+00, -1.895e+01, 2.6435e+01, -2.324e+01, 1.1583e+01, -2.4968e+00),
    9: (12.144, -4.3705e-01, 8.2415e-01, -1.9525e+00, 3.7375e+00, -5.1842e+00, 4.8079e+00, -2.7814e+00, 8.959e-01, -1.2076e-01),
    10: (-12.4999, -8.7849e-02, 1.1326e-01, -2.3606e-01, 3.7293e-01, -4.6332e-01, 3.5196e-01, -1.5805e-01, 3.8685e-02, -3.9039e-03),
    11: (-16.8121, 2.1067e-02, -8.4602e-02, 2.2674e-01, -2.6911e-01, 1.5527e-01, -4.7816e-02, 7.8459e-03, -6.0513e-04, 1.3495e-05),
    12: (3.5215, -3.7798e-01, 3.6379e-01, -2.0521e-01, 8.1543e-02, -2.2269e-02, 4.0075e-03, -4.5053e-04, 2.8598e-05, -7.8123e-07),
    13: (-10.4313, -1.7495e-01, 1.4778e-01, -8.5704e-02, 3.3142e-02, -8.5335e-03, 1.435e-03, -1.524e-04, 9.4077e-06, -2.6008e-07),
}  # fmt: skip


def build(first, last, epd, angle=1.0):
    """The surfaces first to last of the table. The stop is the first of them."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number in range(first, last + 1):
        radius, thickness, glass = ROWS[number - 1]
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == first:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    return opm["analysis_results"]["parax_data"].fod.efl


# No F-number is given; F/4 only sets the pupil.
lens = build(1, len(ROWS), 3.48 / 4, HALF_FIELD)
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
out = {"f": focal_length(lens), "ih": abs(float(ray[-1][0][1]))}
for number in range(1, 7):
    out[f"f_element{number}"] = focal_length(build(2 * number, 2 * number + 1, 0.1))
print(json.dumps(out))
