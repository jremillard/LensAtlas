"""Miniature camera lens, 5 elements, 2.98 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.736902

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.489, -0.036729, 0.63341, -5.7592, 31.842, -110.53, 242.48, -326.72, 246.97, -80.48),
    3: (-64.745, 0.19468, -0.5489, 1.866, -5.9632, 11.579, -11.589, 0.97014, 5.3507, -2.2065),
    4: (35.2665, -0.24465, 0.49088, -6.7769, 49.422, -222.72, 608.94, -994.05, 888.18, -335.72),
    5: (-99.0, 0.021837, -1.9427, 9.7097, -28.065, 50.398, -54.872, 34.033, -10.373, 1.0164),
    6: (30.8855, 0.18383, -2.5236, 11.372, -31.307, 55.384, -62.07, 42.503, -16.233, 2.6526),
    7: (0.5694, 0.060199, -0.54389, 0.19434, 0.99185, -1.6566, 1.0544, -0.23972, 0.0, 0.0),
    8: (9.4085, 0.17648, -0.32546, -0.8113, 2.5727, -2.7849, 1.5312, -0.42391, 0.040605, 0.002578),
    9: (-3.8784, 0.0089828, 0.098804, -0.68025, 1.2111, -0.96806, 0.4165, -0.10057, 0.012879, -0.00068365),
    10: (-0.0691, 0.24202, -0.92651, 1.662, -1.7276, 1.107, -0.43749, 0.10395, -0.013659, 0.00076617),
    11: (-2.5457, -0.29784, 0.27344, -0.17542, 0.078135, -0.024402, 0.0052549, -0.00074082, 6.1135e-05, -2.2229e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.408, 0.1713, 1.55),  # 1
    (0.0, 0.2934, 1.55),  # 2: stop
    (3.5668, 0.3692, None),
    (-5.7515, 0.24, 1.67),
    (13.099, 0.03, None),  # 5
    (13.0959, 0.7135, 1.55),
    (-2.5855, 0.1671, None),
    (-4.5392, 0.4702, 1.55),
    (-0.9571, 0.3755, None),
    (-1.8143, 0.3447, 1.55),  # 10
    (1.4081, 0.3859, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.3514, None),  # 13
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
lens = build(ROWS, angle=45.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
