"""US10830998B2/embodiment-4: miniature camera lens, 5 elements, 3.55 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.55 / 2.25
HALF_FIELD = 38.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.972, 0.64, (1.5439, 56)),
    (-10.236, 0.094, None),
    (48.309, 0.356, (1.6613, 20.4)),
    (3.261, 0.503, None),  # 5
    (4876.15, 1.182, (1.5439, 56)),
    (-1.459, 0.65, None),
    (-2.423, 0.295, (1.5346, 56.2)),
    (36.187, 0.175, None),
    (0.0, 0.21, (1.5168, 64.2)),  # 10
    (0.0, 0.05, (1.57683, 31.5)),
    (2.664, 0.504, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    2: (-0.56361, 2.3954e-03, -5.251e-04, -2.4023e-04, -5.5257e-04, -1.4995e-03, -3.5637e-03, -2.2939e-04, -1.2138e-04, -2.6549e-04, -2.1294e-04, -3.7734e-04, -2.6465e-04, -3.5325e-04, -4.6309e-04, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 6.9309e-03, 3.0342e-03, 3.4766e-04, -2.745e-03, -4.7511e-03, -4.864e-03, -6.9761e-04, -1.3785e-03, -7.079e-04, -5.0961e-04, -4.7471e-04, 6.0135e-05, 2.6324e-05, 3.0545e-05, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 2.2531e-03, 5.1392e-03, 3.4065e-04, 8.8919e-04, 4.7536e-04, 2.2024e-03, -2.3264e-05, -2.7967e-05, 3.0293e-04, 3.9162e-05, 2.9026e-04, 1.2885e-04, 1.1526e-04, 1.0394e-04, -4.9266e-05, -2.1493e-05, -8.9615e-05, -7.3907e-05),
    5: (3.9322, 5.739e-03, -1.4558e-03, 1.8646e-03, 2.6521e-03, 2.6167e-03, 1.4918e-03, 3.6344e-04, 2.5515e-04, 3.9184e-04, 2.3432e-04, 3.5254e-04, 8.3784e-05, 1.8056e-05, 1.3047e-04, 4.0473e-05, -6.1049e-05, -1.1803e-05, -8.7969e-05),
    6: (0.0, -1.1438e-02, -5.9687e-03, 2.1925e-04, 4.4166e-04, 9.4471e-05, 6.6584e-04, 3.7933e-04, 3.5651e-04, 1.6283e-04, 1.1838e-04, 9.5564e-05, 5.1417e-06, 1.8159e-05, -2.1763e-06, -6.0243e-06, 5.9617e-06, 2.3446e-06, -3.1935e-06),
    7: (-1.9727, -1.0024e-02, -6.6979e-04, -5.8563e-03, -6.3919e-03, 8.8049e-04, 3.929e-03, 6.5589e-05, -2.7944e-05, 1.8714e-05, 1.8117e-05, 1.9816e-05, 2.8866e-06, 2.1964e-06, 2.1589e-06, 4.1671e-07, 1.6163e-07, -1.6039e-07, -4.8219e-07),
    8: (0.46004, -1.3471e-02, -7.0248e-03, 7.5801e-03, -1.5284e-03, 2.1891e-03, -2.2585e-05, 2.4121e-04, 3.4786e-05, 3.1051e-05, -5.2244e-08, -1.3886e-06, 3.5207e-06, -4.0039e-06, -9.6765e-07, -2.4417e-07, -5.8112e-07, -1.6699e-07, -1.7213e-07),
    9: (0.0, 1.1041e-03, -4.3891e-03, 1.0513e-04, 8.5863e-06, -3.5828e-05, -2.4473e-05, -1.7079e-06, -1.0215e-06, -3.3877e-07, -4.306e-08, 2.0213e-08, -3.4473e-08, -6.7617e-09, 7.9905e-09, -2.3607e-09, -3.6936e-10, -3.3441e-10, -5.8511e-11),
    12: (-20.063, -3.2835e-03, -5.748e-03, -2.9746e-04, -2.822e-05, 2.0292e-06, -9.4159e-06, -5.4561e-07, -1.9525e-09, 3.8602e-08, 3.2395e-09, -3.8448e-09, -1.7079e-09, 1.0333e-10, -1.1394e-10, -1.5242e-11, -1.8945e-11, 3.8149e-12, -1.3666e-12),
}  # fmt: skip

ELEMENTS = {5: 11}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
