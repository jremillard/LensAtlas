"""Telephoto lens, 6 elements, 24 mm, f/3.12. RayOptics 0.9.12.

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
EPD = 7.48693

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1242, 3.8195e-05, 8.9268e-07, -3.0919e-07, -1.7955e-08, 9.2195e-09, -1.0457e-09, 5.7892e-11, -1.6057e-12, 1.773e-14),
    3: (-99.0, 0.0032729, -0.00056731, -7.919e-05, 6.6662e-05, -1.8017e-05, 2.8251e-06, -2.691e-07, 1.4444e-08, -3.3546e-10),
    4: (-82.525, 0.019215, -0.010156, 0.002397, -0.00014606, -8.7718e-05, 3.0815e-05, -4.8313e-06, 3.9127e-07, -1.3219e-08),
    5: (2.1689, 0.022626, -0.0050885, -0.0096609, 0.010578, -0.00557, 0.0017279, -0.00031824, 3.2106e-05, -1.3661e-06),
    6: (0.3487, -0.0017161, 0.0060474, -0.0092524, 0.0084523, -0.0045266, 0.001446, -0.0002713, 2.7586e-05, -1.1722e-06),
    7: (-3.56, -0.0047452, 0.00027844, 0.0035978, -0.0030869, 0.0014456, -0.00042686, 7.9078e-05, -8.3731e-06, 3.8656e-07),
    8: (2.229, 0.0018587, -0.0017638, 0.0023204, -0.0015692, 0.00065375, -0.00017472, 2.9187e-05, -2.7831e-06, 1.1507e-07),
    9: (5.0, 0.0010482, -0.0017047, 0.0024322, -0.0016712, 0.00070587, -0.00019149, 3.2507e-05, -3.1609e-06, 1.3392e-07),
    10: (-98.5401, -0.0014867, -0.0029839, 0.0029293, -0.0008203, 1.3818e-06, 5.6063e-05, -1.3635e-05, 1.3266e-06, -4.7121e-08),
    11: (-30.2307, -0.00094592, -0.0060574, 0.005236, -0.0016774, 0.00020053, 1.7706e-05, -6.8226e-06, 5.5091e-07, -1.1978e-08),
    12: (-71.4323, -0.017544, -0.0045913, 0.0041492, -0.001016, -0.00016536, 0.00014747, -3.4579e-05, 3.7861e-06, -1.6769e-07),
    13: (5.0, -0.01262, -0.0020658, 0.002147, -0.00081316, 0.00014331, -5.8268e-06, -1.9716e-06, 3.1116e-07, -1.4133e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.4402, 0.5, 1.55),  # 1
    (0.0, 4.5803, 1.55),  # 2: stop
    (-28.9937, 1.029, None),
    (-13.7735, 0.6986, 1.62),
    (4.6096, 0.05, None),  # 5
    (4.3019, 0.6836, 1.55),
    (7.0944, 2.1267, None),
    (8.0948, 0.5141, 1.67),
    (17.0385, 2.435, None),
    (-22.4574, 0.45, 1.65),  # 10
    (-10.2443, 0.4263, None),
    (-10.8857, 0.45, 1.55),
    (-256.7479, 1.4673, None),
    (0.0, 0.11, 1.52),
    (0.0, 6.479, None),  # 15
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
lens = build(ROWS, angle=10.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
