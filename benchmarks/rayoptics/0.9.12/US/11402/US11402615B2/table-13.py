"""US11402615B2/table-13: seven-element 5.452 mm phone lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

D_NM = 587.5618
HALF_FIELD = 39.445
EPD = 5.452 / 1.43

A = (1.5357, 74.64)
B = (1.661, 20.53)
C = (1.5444, 55.82)
D = (1.6359, 23.82)
E = (1.5346, 55.69)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A16
    (0.0, -0.775, None),  # 1, stop
    (2.44, 1.317, A, -0.12166, -1.7468e-03, 4.6133e-04, -8.2262e-04, 4.1233e-04, -1.6825e-04, 3.2314e-05, -2.856e-06),
    (7.396, 0.155, None, -13.532, -3.1949e-02, 1.6517e-02, -6.0427e-03, 1.4912e-03, -3.5747e-04, 7.6501e-05, -8.1108e-06),
    (4.107, 0.232, B, 4.2869, -6.5469e-02, 3.153e-02, -8.1666e-03, 2.7126e-03, -1.2276e-03, 3.3338e-04, -2.601e-05),
    (3.669, 0.588, None, 4.4968, -3.9283e-02, 5.6373e-03, 2.3648e-02, -2.8385e-02, 1.7213e-02, -5.5481e-03, 7.4092e-04),
    (17.072, 0.247, B, 98.74, -4.6203e-02, 2.6369e-02, -5.5753e-02, 5.0782e-02, -2.6504e-02, 7.1624e-03, -7.6719e-04),
    (7.08, 0.076, None, -56.759, -4.1357e-02, 4.6796e-02, -7.3584e-02, 5.2534e-02, -2.1923e-02, 5.1454e-03, -5.0466e-04),
    (14.539, 0.61, C, -10.756, -4.8999e-02, 4.4997e-02, -4.3423e-02, 1.9435e-02, -4.0586e-03, 3.8202e-04, -8.7561e-06),
    (809.402, 0.24, None, 11.081, -5.5094e-02, 1.766e-02, -1.1446e-02, 3.4436e-03, 1.278e-04, -2.812e-04, 4.4244e-05),
    (3.664, 0.31, D, -33.868, -2.0114e-02, -4.0177e-03, 1.4366e-02, -1.2162e-02, 4.0941e-03, -6.4159e-04, 3.9345e-05),
    (2.998, 0.26, None, -18.56, -7.6651e-02, 2.6404e-02, 5.8242e-03, -9.31e-03, 3.1305e-03, -4.4316e-04, 2.3175e-05),
    (2.629, 0.566, C, -8.4236, 2.9149e-03, -5.3734e-02, 3.4449e-02, -1.1808e-02, 2.1328e-03, -1.9149e-04, 6.8384e-06),
    (-22.223, 0.601, None, 40.241, 5.0512e-02, -6.3989e-02, 2.8713e-02, -7.2505e-03, 1.0303e-03, -7.54e-05, 2.2007e-06),
    (-4.148, 0.531, E, -0.56486, -8.6515e-02, 2.3695e-02, -1.9248e-03, -5.3748e-05, 1.8882e-05, -1.1531e-06, 2.3668e-08),
    (4.011, 0.615, None, -24.052, -5.455e-02, 1.7171e-02, -3.1503e-03, 3.3458e-04, -2.0992e-05, 7.2582e-07, -1.0562e-08),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.119, None),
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


def focal_length(opm):
    return opm["analysis_results"]["parax_data"].fod.efl


lens = build(ROWS, EPD, HALF_FIELD)
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
try:
    ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
    height = abs(float(ray[-1][0][1]))
except TraceError:  # the chief ray is lost
    height = float("nan")

out = {"f": focal_length(lens)}
for number in range(1, 8):
    first = 2 * number - 1  # position in ROWS
    out[f"f_element{number}"] = focal_length(build(ROWS[first : first + 2], 0.1, 1.0))
out["ih"] = height
print(json.dumps(out))
