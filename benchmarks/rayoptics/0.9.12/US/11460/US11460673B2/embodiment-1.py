"""US11460673B2/embodiment-1: miniature camera lens, 7 elements, 4.25 mm, f/1.66. RayOptics 0.9.12.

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
EPD = 4.25 / 1.66
HALF_FIELD = 38.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.287, None),  # 1: stop
    (2.186, 0.622, (1.5441, 55.93)),
    (-24.052, 0.03, None),
    (-18.595, 0.271, (1.5661, 37.71)),
    (8.279, 0.094, None),  # 5
    (2.456, 0.228, (1.6713, 19.24)),
    (1.918, 0.333, None),
    (5.583, 0.8, (1.5441, 55.93)),
    (-18.412, 0.177, None),
    (-1.93, 0.27, (1.6713, 19.24)),  # 10
    (-2.798, 0.06, None),
    (1.922, 0.445, (1.5441, 55.93)),
    (4.456, 0.754, None),
    (5.998, 0.497, (1.5441, 55.93)),
    (1.657, 0.4, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.209, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.56782, -1.1956e-02, -4.2115e-03, -4.4333e-03, -3.1589e-03, 1.887e-03, 0.0, 0.0, 0.0, 0.0),
    3: (9.354, -1.464e-03, -2.8486e-02, 3.2301e-02, -1.7288e-02, 4.07e-03, 0.0, 0.0, 0.0, 0.0),
    4: (1.8767, 1.142e-01, -1.0416e-01, 7.1927e-02, -2.0493e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-9.3421, 8.415e-02, -5.9527e-02, -2.536e-02, -1.0435e-01, 3.1444e-01, -3.6717e-01, 2.3016e-01, -7.5745e-02, 1.0224e-02),
    6: (-9.9556, -8.0151e-02, 1.1605e-01, -2.3247e-01, 1.9125e-01, -6.3631e-02, 7.6513e-03, 0.0, 0.0, 0.0),
    7: (0.048292, -1.7113e-01, 1.5744e-01, -1.5408e-01, 1.9888e-02, 1.491e-01, -1.4148e-01, 4.1319e-02, 5.192e-03, -3.4941e-03),
    8: (-2.4058, -2.7971e-02, 1.7401e-02, 3.9282e-02, -2.8958e-01, 6.3022e-01, -7.5701e-01, 5.2197e-01, -1.944e-01, 3.0486e-02),
    9: (50.0, -9.1986e-02, 1.3597e-01, -2.2824e-01, 2.4305e-01, -1.837e-01, 1.0349e-01, -4.0716e-02, 9.3336e-03, -8.9238e-04),
    10: (-1.5214, 1.4887e-02, 7.9943e-02, -2.2978e-01, 2.8552e-01, -1.7075e-01, 5.2958e-02, -8.0517e-03, 4.3721e-04, 2.7562e-06),
    11: (-6.0457, -1.1593e-01, 2.7672e-01, -5.5624e-01, 7.0934e-01, -5.5017e-01, 2.68e-01, -8.0391e-02, 1.3549e-02, -9.7983e-04),
    12: (-0.19239, -1.9956e-01, 3.1758e-01, -6.0442e-01, 6.9458e-01, -5.1246e-01, 2.4235e-01, -7.0848e-02, 1.1607e-02, -8.097e-04),
    13: (-3.1463, -1.8777e-02, 5.227e-02, -1.6398e-01, 1.7079e-01, -1.0129e-01, 3.6347e-02, -7.6547e-03, 8.6563e-04, -4.0516e-05),
    14: (1.3878, -2.7261e-01, 1.2496e-01, -3.5378e-02, -1.6885e-02, 1.9063e-02, -6.7328e-03, 1.1702e-03, -1.0194e-04, 3.5656e-06),
    15: (-0.72961, -2.7801e-01, 1.6498e-01, -8.0238e-02, 2.5649e-02, -5.1483e-03, 6.333e-04, -4.5308e-05, 1.6397e-06, -1.9642e-08),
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
