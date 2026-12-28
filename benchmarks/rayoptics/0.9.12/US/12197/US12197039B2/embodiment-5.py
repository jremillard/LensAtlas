"""US12197039B2/embodiment-5: eight-element miniature camera lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618

L1 = L3 = L7 = (1.547, 56.1)
L2 = L5 = (1.68, 20.4)
L4 = L6 = (1.571, 37.3)
L8 = (1.537, 55.7)
FILTER = (1.517, 64.2)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A20
    (0.0, -0.5177, None),
    (2.9923, 0.8638, L1, 0.0029, -7.0789e-04, 4.5347e-03, -7.9718e-03, 8.1107e-03, -5.0106e-03, 1.9001e-03, -4.3386e-04, 5.4833e-05, -2.9563e-06),
    (11.5141, 0.0317, None, -0.1401, 5.7665e-03, -1.4084e-02, 1.5877e-02, -1.2552e-02, 7.2109e-03, -2.8535e-03, 7.2453e-04, -1.0521e-04, 6.5908e-06),
    (6.9, 0.2346, L2, 0.0941, 7.1482e-03, -1.5385e-02, 1.9893e-02, -1.7926e-02, 1.1321e-02, -4.6796e-03, 1.2039e-03, -1.7552e-04, 1.1093e-05),
    (4.4325, 0.2865, None, -0.0252, 4.8566e-03, -2.3203e-03, 4.0746e-03, -4.6909e-03, 3.9653e-03, -2.068e-03, 6.4138e-04, -1.0868e-04, 7.6927e-06),
    (9.4354, 0.3259, L3, 5.7227, -7.9421e-03, 3.9255e-03, -5.54e-03, 6.8104e-03, -5.0672e-03, 2.3854e-03, -6.8424e-04, 1.1167e-04, -7.9461e-06),
    (9.0994, 0.3381, None, -98.7768, 3.4082e-03, -5.2974e-04, -7.6342e-03, 1.2156e-02, -1.0151e-02, 5.1576e-03, -1.5774e-03, 2.6788e-04, -1.9271e-05),
    (195.8708, 0.6273, L4, 0.0, -1.4443e-02, 1.2459e-02, -2.8343e-02, 3.1682e-02, -2.2565e-02, 1.0202e-02, -2.855e-03, 4.5288e-04, -3.1322e-05),
    (-9.4745, 0.248, None, 0.0, -2.174e-03, -1.9613e-02, 2.8636e-02, -2.8909e-02, 1.8375e-02, -7.3516e-03, 1.7936e-03, -2.4333e-04, 1.4052e-05),
    (101.6101, 0.2346, L5, 0.0, -1.4628e-02, -1.0593e-02, 1.1721e-02, -6.8519e-03, 2.643e-03, -6.8045e-04, 1.1173e-04, -1.0467e-05, 4.1486e-07),
    (12.7096, 0.6396, None, 0.0, -1.5517e-02, -4.9795e-03, 5.975e-03, -3.174e-03, 1.0819e-03, -2.4602e-04, 3.5641e-05, -2.9468e-06, 1.0487e-07),
    (703.99, 0.6034, L6, 0.0, -3.7976e-03, -7.2344e-04, -9.2172e-04, 8.1637e-04, -3.4706e-04, 8.385e-05, -1.1735e-05, 8.773e-07, -2.6832e-08),
    (-18.0151, 0.768, None, 0.0, -1.061e-02, 1.5748e-04, -9.6724e-05, 1.265e-04, -4.9549e-05, 9.8292e-06, -1.0323e-06, 5.4974e-08, -1.1748e-09),
    (5.868, 1.0164, L7, -3.3425, -6.3779e-03, -2.8602e-04, -3.6789e-04, 9.2721e-05, -8.935e-06, 2.323e-07, 1.974e-08, -1.444e-09, 2.6616e-11),
    (33.7108, 1.0306, None, 0.0, 6.8206e-03, -1.6184e-03, -2.6358e-04, 9.3606e-05, -1.1355e-05, 7.4008e-07, -2.7418e-08, 5.4233e-10, -4.4313e-12),
    (-3.9853, 0.6412, L8, -1.2962, 1.3228e-03, -1.5653e-03, 3.0921e-04, -2.6569e-05, 1.292e-06, -3.8275e-08, 6.8784e-10, -6.9157e-12, 2.9884e-14),
    (11.231, 0.4217, None, 0.0, -2.6992e-03, -1.1654e-03, 2.4256e-04, -2.2695e-05, 1.2045e-06, -3.8412e-08, 7.2794e-10, -7.5391e-12, 3.279e-14),
    (0.0, 0.5358, FILTER),
    (0.0, 0.1455, None),
]  # fmt: skip


def build(rows, epd):
    """The stop is the first surface."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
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


def focal_length(opm):
    return opm["analysis_results"]["parax_data"].fod.efl


out = {"f": focal_length(build(ROWS, 7.3 / 4.0))}
for number in range(1, 9):
    first = 2 * number - 1  # position in ROWS
    out[f"f_element{number}"] = focal_length(build(ROWS[first : first + 2], 0.1))
print(json.dumps(out))
