"""Miniature camera lens, 7 elements, 1.17 mm, f/1.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.859162

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-25.8306, -0.001555, -4.7647e-07, -1.6844e-06, 1.0143e-06, -3.565e-08),
    2: (-0.873, 0.0021369, 0.0067554, 0.0041736, -0.0015156, 2.1724e-05),
    3: (0.3268, 0.0020313, -0.0095916, -0.0024081, -0.010379, 0.0),
    4: (1.818, 0.016921, -0.0004383, -0.022111, -0.0063648, 0.0),
    5: (20.038, -0.010556, -0.01158, -0.016975, -0.002823, 0.0),
    6: (-18.7054, 0.011054, -0.010891, -0.002222, -0.0061912, 0.0),
    8: (0.6978, -0.0055083, 0.003299, 0.0, 0.0, 0.0),
    9: (1.4705, -0.027053, 0.022625, 0.0092111, -0.002978, 0.0),
    10: (-50.4459, -0.12615, 0.033542, -0.018648, -0.011563, 0.0),
    11: (-7.5312, -0.053907, 0.058428, -0.024414, -0.00023524, 0.0),
    12: (-11.1573, 0.0021277, 0.013774, -0.0019614, -0.0033607, 0.0),
    13: (-3.692, -0.037354, -0.021428, 0.002385, 0.0021489, 0.0),
    14: (9.718, -0.060284, -0.061189, 0.01037, 0.0039951, 0.0),
    15: (0.0, -0.098888, 0.011824, -0.00068139, 0.00050016, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.0872, 0.25, 1.54),  # 1
    (0.8846, 2.1774, None),
    (1.9307, 0.3383, 1.55),
    (2.547, 0.4152, None),
    (-10.431, 0.239, 1.67),  # 5
    (-12.2179, 0.2969, None),
    (0.0, -0.2387, None),
    (2.2588, 0.7502, 1.55),
    (-2.7203, 0.3944, None),
    (3.1672, 0.26, 1.67),  # 10
    (1.2493, 0.0483, None),
    (1.7227, 1.1251, 1.54),
    (-1.4035, 0.3134, None),
    (-6.3431, 0.25, 1.67),
    (3.3322, 0.8804, None),  # 15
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
lens = build(ROWS, angle=75.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
