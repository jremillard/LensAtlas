"""US10830995B2/embodiment-3: miniature camera lens, 6 elements, 3.807 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.807 / 2.1
HALF_FIELD = 38.375

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (1.8233, 0.23, (1.6713, 19.24)),
    (1.349, 0.029, None),
    (1.4854, 0.612, (1.5445, 55.99)),
    (-20.0352, 0.533, None),  # 5
    (-10.1357, 0.23, (1.9229, 18.9)),
    (-33.6189, 0.252, None),
    (-2.3679, 0.688, (1.5449, 55.93)),
    (-1.7789, 0.03, None),
    (3.9265, 0.585, (1.5352, 56.09)),  # 10
    (-9.3145, 0.588, None),
    (-1.4778, 0.23, (1.5352, 56.09)),
    (6.9638, 0.134, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.0534, -4.7768e-02, -8.66e-03, 1.1192e-02, -1.2469e-01, 2.3304e-01, -2.1117e-01, 7.726e-02),
    3: (-3.519, -9.0868e-03, 2.1302e-02, -2.3747e-01, 3.8526e-01, -3.6153e-01, 1.709e-01, -2.1346e-02),
    4: (-4.8703, 8.8851e-02, 2.8474e-04, -1.1942e-01, 1.7372e-01, -7.3445e-02, -1.7179e-02, 1.4645e-02),
    5: (31.831, -3.7726e-02, -1.7636e-02, 1.0512e-01, -2.0983e-01, 3.0467e-01, -2.5018e-01, 7.5559e-02),
    6: (33.572, -1.7992e-01, -1.2077e-02, 7.302e-02, -3.324e-02, -1.2916e-02, 4.1418e-02, -2.6868e-02),
    7: (-93.754, -1.3902e-01, 1.15e-02, 2.0442e-02, 3.3261e-03, 6.5101e-04, -4.6732e-03, 2.519e-03),
    8: (2.5201, 8.8741e-02, -6.6031e-02, 1.0661e-02, 3.4415e-03, -3.4755e-03, -3.2169e-03, 3.6352e-03),
    9: (-4.2811, -7.3503e-02, 2.0418e-02, -6.0669e-03, -2.1179e-03, -3.289e-04, 2.758e-04, 2.5151e-04),
    10: (1.377, -5.8486e-02, 3.0156e-03, -3.8117e-03, -8.1494e-04, 1.6302e-04, 6.1374e-05, -4.5698e-06),
    11: (22.52, -7.7816e-03, -1.229e-02, 3.7379e-04, 2.8778e-04, 4.7129e-05, 5.5106e-06, -1.0347e-06),
    12: (-2.6484, -5.5825e-02, 9.8109e-03, 1.2748e-03, -4.1291e-05, -3.1018e-05, -9.6165e-06, 2.5111e-07),
    13: (3.3943, -4.8897e-02, 1.3371e-02, -1.9043e-03, 2.4211e-06, 1.2257e-05, 8.9576e-07, -1.7678e-07),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
opm.update_model()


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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
