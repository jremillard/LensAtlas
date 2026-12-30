"""Miniature camera lens, 7 elements, 6.6 mm, f/1.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.3309

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.6692, -0.00089307, -0.00052644, -1.9419e-05, 1.6399e-05, -1.4046e-05, 2.1432e-06, 4.4444e-08, -2.6002e-08, 1.3079e-09),
    2: (-99.0, 0.020341, -0.025562, 0.014657, -0.0055207, 0.0013887, -0.00022963, 2.3966e-05, -1.4313e-06, 3.7362e-08),
    4: (83.1487, 0.029771, -0.029489, 0.017548, -0.0064223, 0.0015492, -0.00024532, 2.4404e-05, -1.3859e-06, 3.4264e-08),
    5: (-1.6335, 0.023921, -0.021099, 0.010058, -0.0017352, -0.00021947, 0.00017804, -4.0166e-05, 4.3196e-06, -1.8605e-07),
    6: (-5.7701, 0.011435, -0.0098023, -0.00040773, 0.0032335, -0.0015516, 0.00037875, -5.5077e-05, 4.5735e-06, -1.6703e-07),
    7: (52.1616, 0.0066599, -0.043421, 0.038749, -0.016541, 0.0038425, -0.00048464, 2.7188e-05, 1.3897e-07, -5.7715e-08),
    8: (2.5765, 0.020774, -0.052223, 0.045969, -0.01986, 0.0045573, -0.00053697, 2.5785e-05, 0.0, 0.0),
    9: (-99.0, 0.0051815, -0.013255, 0.0076505, -0.0029453, 0.00073356, -0.00010245, 6.0294e-06, 0.0, 0.0),
    10: (-4.8207, -0.031763, 0.01937, -0.0082258, 0.0025755, -0.00037516, -7.7391e-06, 5.3552e-06, 0.0, 0.0),
    11: (0.525, -0.061253, 0.029349, -0.013471, 0.0027471, 0.00056574, -0.00046702, 6.5178e-05, 0.0, 0.0),
    12: (99.0, -0.025196, 0.00061268, -0.004331, 0.0018384, -0.00059797, 3.3565e-05, 0.0, 0.0, 0.0),
    13: (74.6117, -0.025944, 0.0096467, -0.013259, 0.011789, -0.0070981, 0.0025712, -0.00051004, 4.3329e-05, 0.0),
    14: (58.7695, -0.081521, 0.023889, -0.0089121, 0.0044364, -0.0018044, 0.00039525, -3.1655e-05, 0.0, 0.0),
    15: (-25.203, -0.039126, 0.0061123, -0.00045942, -0.00023088, 7.2717e-05, -8.881e-06, 4.3216e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.3983, 1.2592, 1.55),  # 1
    (10.9396, 0.3779, None),
    (0.0, -0.2779, None),
    (25.4452, 0.45, 1.67),
    (7.3036, 0.1453, None),  # 5
    (3.7361, 0.9673, 1.55),
    (17.6681, 0.025, None),
    (9.0865, 0.7555, 1.55),
    (-65.8367, 0.025, None),
    (3.8387, 0.38, 1.67),  # 10
    (2.1493, 0.9111, None),
    (23.1364, 0.7432, 1.67),
    (-16.4255, 0.5903, None),
    (-16.2052, 0.75, 1.55),
    (4.5116, 0.1496, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.5385, None),  # 17
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=22.6)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
