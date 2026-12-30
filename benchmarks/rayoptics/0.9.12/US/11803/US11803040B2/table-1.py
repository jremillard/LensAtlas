"""Miniature camera lens, 9 elements, 5.229 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 2.75211

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-21.45, -0.0056286, -0.0037248, 0.005934, -0.0030245, 0.00084115, -0.00013077, 8.9923e-06, -1.2222e-09, -1.7712e-08),
    3: (-11.912, -0.0067226, -0.0062712, 0.01299, -0.0079238, 0.0026682, -0.00049819, 4.081e-05, -1.5289e-07, -1.113e-07),
    5: (-0.24726, -0.0079113, -0.00083999, 0.0028432, -0.0011917, 0.00028298, -5.1942e-06, -5.3328e-06, 1.6707e-06, -1.1539e-06),
    6: (-643.57, -0.036132, 0.035403, -0.023555, 0.0094779, -0.0017223, 4.8924e-05, 2.096e-06, -6.5612e-08, 5.95e-07),
    7: (-9.3197, -0.041429, 0.044951, -0.025108, 0.0081652, -0.0014702, 5.2308e-05, -3.6475e-07, -2.3715e-06, 1.8932e-06),
    8: (-9.6064, 0.033599, -0.023202, 0.023432, -0.012137, 0.0028574, -0.00014161, -4.3377e-05, -4.2606e-07, 9.4985e-07),
    9: (-19.501, -0.012615, -0.001051, 0.0032295, -0.00076921, 8.8586e-05, -0.00010115, 4.7905e-05, -2.0331e-06, -3.0565e-06),
    10: (-20.685, 0.0014429, -0.00045772, 0.00011348, 0.00015913, 4.1359e-05, -8.3518e-06, -9.1167e-06, -2.4177e-06, 8.3682e-07),
    11: (-8.7007, 0.0025057, 0.00071252, 2.6375e-05, -4.9511e-05, -5.1693e-06, 1.4652e-05, 7.5468e-06, 9.4741e-07, -1.4482e-06),
    12: (-198.61, -0.0018818, -0.0079534, 0.00037807, 0.00029147, -0.00014247, -2.0028e-05, 1.1287e-05, -4.7768e-07, 1.025e-08),
    13: (9.9518, -0.010864, -0.0035968, 8.0131e-05, -0.00072492, -0.00015445, 3.0295e-05, 1.8437e-05, 3.6387e-07, 2.3503e-07),
    14: (27.512, -0.04194, 0.020824, -0.0066828, -0.0028329, 0.0026407, -0.00075626, 8.6654e-05, 4.0495e-07, 8.6692e-08),
    15: (4.6276, -0.010186, 0.026537, -0.020488, 0.008186, -0.0015288, 9.1584e-05, 8.1963e-07, -8.4063e-08, -7.0669e-10),
    16: (-266.66, -0.027895, 0.017744, -0.0075218, 0.0024873, -0.00047424, 3.6621e-05, -1.9551e-07, -2.0203e-10, -1.3526e-09),
    17: (-4.8059, -0.0099754, -0.0046352, -0.00054993, 8.5835e-05, -8.7309e-06, 4.4936e-06, -2.5331e-07, 1.1455e-09, -1.7601e-10),
    18: (-6.4522, 0.018857, -0.01337, 0.0021944, -0.00016181, 7.6752e-06, -4.634e-07, 1.6893e-08, 2.4953e-12, 1.2914e-12),
    19: (5.2019, -0.084214, 0.017055, -0.0011538, -3.4504e-05, 9.2845e-06, -4.824e-07, 8.3405e-09, -6.1472e-13, -1.6856e-13),
    20: (-1.1168, -0.080358, 0.020549, -0.0039457, 0.00048857, -3.6218e-05, 1.448e-06, -2.3838e-08, 2.0043e-14, 1.348e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.061, None),  # 1
    (6.599, 0.328, 1.64),
    (4.775, 0.733, None),
    (0.0, -0.299, None),  # 4: stop
    (2.572, 0.758, 1.5444),  # 5
    (2834.115, 0.109, None),
    (3.014, 0.247, 1.64),
    (2.267, 0.418, None),
    (9.343, 0.394, 1.5444),
    (-10.369, 0.08, None),  # 10
    (-7.79, 0.22, 1.5444),
    (10.863, 0.197, None),
    (11.42, 0.437, 1.5444),
    (-11.933, 0.145, None),
    (-6.098, 0.22, 1.64),  # 15
    (-15.883, 0.166, None),
    (2.532, 0.608, 1.5444),
    (4.541, 0.733, None),
    (12.94, 0.891, 1.5308),
    (2.344, 0.487, None),  # 20
    (0.0, 0.21, 1.5168),
    (0.0, 0.207, None),  # 22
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
lens = build(ROWS, angle=40.3)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
