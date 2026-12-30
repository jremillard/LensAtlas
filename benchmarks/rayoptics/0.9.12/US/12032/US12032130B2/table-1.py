"""Wide-angle lens, 6 elements, 3.312 mm, f/2.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.47857

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-36.503, 0.13996, -0.085632, 0.051973, -0.025309, 0.009048, -0.0022443, 0.00035695, -3.2342e-05, 1.2628e-06),
    3: (33.722, 0.1875, -0.082358, 0.039575, 0.018907, -0.051856, 0.04554, -0.020876, 0.0048562, -0.00045609),
    4: (0.83177, 0.014072, -0.07644, 0.28454, -0.68277, 0.99612, -0.91124, 0.50212, -0.15212, 0.019527),
    5: (-90.0, -0.0081077, -0.017712, 0.023153, -0.032696, -0.027489, 0.10518, -0.10015, 0.042438, -0.006895),
    7: (80.0, -0.029291, -0.081872, 0.18417, -0.69344, 1.6874, -2.8978, 3.2628, -2.1646, 0.63208),
    8: (-3.4779, -0.02158, -0.22186, 0.71701, -2.155, 4.3289, -5.619, 4.5165, -2.0471, 0.39878),
    9: (5.3892, -0.14532, 0.089258, -0.19083, 0.31825, -0.43973, 0.44631, -0.28502, 0.099032, -0.014488),
    10: (-23.625, -0.014036, -0.030912, 0.04933, -0.0591, 0.05038, -0.026616, 0.0082053, -0.0013465, 9.0491e-05),
    11: (-1.5232, -0.027997, 0.015425, -0.03793, 0.059926, -0.045485, 0.019202, -0.0046331, 0.00059667, -3.1749e-05),
    12: (-1.6479, 0.09219, -0.13516, 0.11642, -0.072099, 0.031077, -0.0085763, 0.0014252, -0.00012976, 4.9727e-06),
    13: (5.2806, -0.05542, 0.0079241, 0.0017926, -0.00099099, 0.00020162, -2.2977e-05, 1.5333e-06, -5.6088e-08, 8.7115e-10),
    14: (-5.232, -0.045714, 0.014359, -0.003356, 0.00055595, -6.3659e-05, 4.8026e-06, -2.2395e-07, 5.7884e-09, -6.298e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -2.131, None),  # 1
    (-6.827, 0.35, 1.5444),
    (9.725, 1.115, None),
    (2.449, 0.522, 1.5444),
    (22.808, 0.144, None),  # 5
    (0.0, 0.196, None),  # 6: stop
    (-25.684, 0.57, 1.5444),
    (-2.016, 0.02, None),
    (7.81, 0.255, 1.661),
    (2.586, 0.58, None),  # 10
    (-5.502, 1.388, 1.5444),
    (-1.106, 0.385, None),
    (12.809, 0.467, 1.5876),
    (1.163, 0.607, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.69, None),  # 16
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
lens = build(ROWS, angle=62.1)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
