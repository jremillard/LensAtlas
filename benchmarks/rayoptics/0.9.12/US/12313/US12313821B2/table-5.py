"""Camera lens, 6 elements, 11.695 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 4.87221

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.00077775, -0.00076229, 0.00085745, -0.00055542, 0.00020217, -4.3318e-05, 5.2903e-06, -3.3181e-07, 7.4062e-09),
    2: (0.0, -0.030837, 0.026168, -0.016239, 0.0073156, -0.0022242, 0.00043177, -5.0646e-05, 3.2436e-06, -8.6424e-08),
    3: (0.0, -0.004972, 0.029577, -0.025261, 0.011927, -0.0032761, 0.00048621, -2.6722e-05, -1.5502e-06, 1.8942e-07),
    4: (0.0, 0.02454, 0.018011, -0.02848, 0.021555, -0.011561, 0.0046093, -0.0012568, 0.00020139, -1.4044e-05),
    5: (0.0, -0.071775, 0.030009, -0.013874, -0.02192, 0.032451, -0.018031, 0.0051932, -0.00077463, 4.7459e-05),
    6: (0.0, -0.13087, 0.051248, 0.016108, -0.04734, 0.038062, -0.016639, 0.0042281, -0.00058849, 3.4805e-05),
    7: (0.0, -0.047573, 0.024783, 0.06902, -0.088645, 0.051323, -0.01733, 0.003509, -0.00039304, 1.8485e-05),
    8: (0.0, 0.0059768, 0.024952, -6.5957e-05, -0.014352, 0.0095323, -0.0027668, 0.00031234, 1.784e-05, -5.2113e-06),
    9: (0.0, -0.0074208, 0.020765, -0.023968, 0.018627, -0.01116, 0.0043379, -0.0010057, 0.00011588, -4.0102e-06),
    10: (0.0, -0.064596, 0.079102, -0.062716, 0.035799, -0.014686, 0.0040956, -0.00073338, 7.5836e-05, -3.4173e-06),
    11: (0.0, -0.17516, 0.10203, -0.050571, 0.018804, -0.0050196, 0.00091638, -0.00010809, 7.4427e-06, -2.2746e-07),
    12: (0.0, -0.12187, 0.05318, -0.021236, 0.0063406, -0.0013513, 0.00019529, -1.7993e-05, 9.4322e-07, -2.1127e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.81234, 1.808, 1.5444),  # 1
    (13.71873, 0.093, None),
    (-43.88017, 0.35, 1.6359),
    (7.86986, 0.634, None),
    (4.04515, 0.292, 1.6501),  # 5
    (3.5474, 0.132, None),
    (16.28474, 0.424, 1.6152),
    (29.88025, 0.949, None),
    (-4.14052, 0.649, 1.67),
    (-4.69071, 0.346, None),  # 10
    (3.59453, 0.483, 1.5444),
    (3.2121, 0.3, None),
    (0.0, 0.21, 1.5168),
    (0.0, 4.431, None),  # 14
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
lens = build(ROWS, angle=23.27)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
