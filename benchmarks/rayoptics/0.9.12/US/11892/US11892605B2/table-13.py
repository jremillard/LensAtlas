"""Camera lens, 6 elements, 11.6 mm, f/2.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 5.20179

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (3.1084, -0.00059182, 1.6412e-05, -2.9967e-05, 9.2372e-06, -1.6765e-06, 1.8541e-07, -1.2219e-08, 4.4946e-10, -7.0513e-12),
    3: (-6.572, 0.0031421, -0.00055803, 8.5897e-05, -8.4413e-06, 1.7716e-07, 7.7892e-08, -1.0541e-08, 5.7909e-10, -1.2297e-11),
    4: (-5.9269, -0.010401, -0.00050886, -0.00016404, 0.00024207, -9.9605e-05, 2.3056e-05, -3.1242e-06, 2.3029e-07, -7.1604e-09),
    5: (-3.4561, -0.0068107, -0.00072057, -0.00023155, 0.00032835, -0.00013165, 2.7903e-05, -3.2313e-06, 1.8756e-07, -4.0365e-09),
    6: (42.992, 0.0044968, -0.0032943, 0.0011877, -0.0004177, 0.00015888, -5.2952e-05, 1.0896e-05, -1.1643e-06, 4.9796e-08),
    7: (27.136, -0.0015651, -0.0073109, 0.004472, -0.0014014, 0.00022433, -1.3724e-05, -7.2894e-07, 1.3682e-07, -4.742e-09),
    8: (-22.591, -0.0058346, 0.00061115, 0.00047016, 0.00031241, -0.00030958, 9.9435e-05, -1.5932e-05, 1.2959e-06, -4.285e-08),
    9: (1.3878, -0.012953, 0.0061871, -0.0028499, 0.0013063, -0.00040878, 7.7882e-05, -8.3655e-06, 4.4097e-07, -7.7479e-09),
    11: (-1.0709, -0.010076, 0.0014902, -0.00041279, 4.1478e-05, 4.6956e-05, -2.304e-05, 4.8382e-06, -4.8982e-07, 1.9397e-08),
    12: (11.528, -0.0011137, 0.00045159, -0.00057643, 0.00035561, -0.00012818, 2.988e-05, -4.3005e-06, 3.5365e-07, -1.2704e-08),
    13: (-6.5493, -0.0046164, 0.00013537, -1.1308e-06, -2.3894e-07, 2.5291e-08, -8.4301e-10, 9.1646e-12, 0.0, 0.0),
    14: (-1.6691, -0.0030076, 0.00010178, -1.8895e-06, -1.7842e-08, 1.3526e-09, -2.0283e-11, 1.2134e-13, -2.624e-16, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -3.892, None),  # 1
    (8.306, 0.89, 1.5444),
    (-25.146, 0.718, None),
    (6.706, 0.35, 1.64),
    (3.606, 0.74, None),  # 5
    (-17.28, 0.57, 1.5444),
    (-14.557, 0.03, None),
    (11.371, 0.424, 1.64),
    (11.5, 0.17, None),
    (0.0, 0.388, None),  # 10: stop
    (11.46, 0.624, 1.5444),
    (-12.058, 5.623, None),
    (-13.353, 2.376, 1.5444),
    (9.605, 1.193, None),  # 14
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
lens = build(ROWS, angle=32.44)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
