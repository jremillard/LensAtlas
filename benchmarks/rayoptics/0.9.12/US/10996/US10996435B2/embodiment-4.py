"""US10996435B2/embodiment-4: seven-element miniature camera lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 39.751
EPD = 4.2 / 1.55

L1 = L2 = L6 = L7 = (1.546, 56.11)
L3 = (1.666, 20.37)
L4 = (1.695, 49.34)
L5 = (1.728, 46.11)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A16
    (2.2934, 0.3087, L1, -3.3258, -1.5643e-02, -1.049e-02, -2.6942e-03, 3.4237e-03, -8.1079e-04, 0, 0),
    (2.002, 0.0822, None, -9.635, 5.3634e-02, -1.2585e-01, 9.7778e-02, -3.6595e-02, 5.0409e-03, 0, 0),
    (2.1176, 0.7083, L2, -16.0865, 1.6921e-01, -2.3324e-01, 2.5252e-01, -1.7325e-01, 7.8611e-02, -2.1592e-02, 2.5917e-03),
    (-19.5471, 0.02, None, 3.1693, -2.9663e-02, 9.6428e-02, -1.687e-01, 1.6971e-01, -9.5764e-02, 2.8616e-02, -3.5841e-03),
    (0.0, 0.02, None),
    (3.4003, 0.25, L3, -15.6615, -4.9737e-02, 1.2067e-01, -2.3864e-01, 2.7159e-01, -1.8133e-01, 6.6603e-02, -1.0419e-02),
    (2.0756, 0.3484, None, 1.0639, -8.3288e-02, 2.8844e-02, 3.8419e-02, -1.5165e-01, 1.8822e-01, -1.0866e-01, 2.4611e-02),
    (12.4313, 0.4794, L4, -33.7449, -1.6402e-02, -6.5879e-03, 2.9325e-02, -9.3314e-02, 1.2163e-01, -7.9098e-02, 2.0197e-02),
    (-11.3947, 0.623, None, -133.3738, -3.7392e-02, -3.8382e-02, 7.4534e-02, -1.1562e-01, 9.4542e-02, -4.1199e-02, 7.3555e-03),
    (-5.0016, 0.448, L5, 0.0, -4.0207e-02, -4.4159e-02, 9.2073e-03, 4.794e-03, 6.2239e-04, -7.7394e-04, 8.0012e-05),
    (-2.2648, 0.02, None, -0.2205, -1.7307e-01, 2.6742e-01, -2.1281e-01, 1.01e-01, -2.5576e-02, 2.9796e-03, -9.8755e-05),
    (-3.6062, 0.6107, L6, -18.7798, -3.1439e-01, 4.4473e-01, -2.9798e-01, 1.1137e-01, -2.2863e-02, 1.828e-03, 4.3976e-05),
    (-2.2955, 0.2632, None, -0.3192, 8.6891e-03, -8.8681e-04, 4.587e-03, 6.2987e-04, -1.4274e-03, 3.6685e-04, -2.841e-05),
    (-2.6931, 0.45, L7, -0.3933, -7.3882e-02, 3.2655e-02, -4.5719e-03, 2.2544e-04, -3.4911e-06, 5.5681e-07, 0),
    (2.4503, 0.5792, None, -13.6396, -4.3626e-02, 1.5312e-02, -3.6665e-03, 5.0867e-04, -3.9599e-05, 1.4485e-06, -1.4827e-08),
    (0.0, 0.21, (1.516, 56.11)),
    (0.0, 0.1163, None),
]  # fmt: skip


def build(rows, stop, epd, angle=1.0):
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
        if i == stop:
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


lens = build(ROWS, 5, EPD, HALF_FIELD)
out = {"f": focal_length(lens)}
for number, first in enumerate((0, 2, 5, 7, 9, 11, 13), start=1):  # position in ROWS
    out[f"f_element{number}"] = focal_length(build(ROWS[first : first + 2], 1, 0.1))
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
out["ih"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
