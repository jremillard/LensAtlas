"""US8125561B2/example-4: zoom lens, 10 elements, 4.424 to 20.2 mm, f/3.38 to 5.4. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d7, d11, d14, d19, d21
    1: (4.42436, 3.3781, 36.425, 0.26805, 5.30251, 3.56505, 3.33728, 0.82216),
    2: (9.46005, 4.5537, None, 2.74497, 2.83158, 1.60785, 3.73709, 2.36919),
    3: (20.20005, 5.4014, None, 5.43426, 0.12963, 0.5, 3.41463, 3.82216),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.8436, 4.9876e-04, -6.8388e-06, 0.0, 0.0),
    6: (-1.0399, 2.7188e-04, -5.6584e-06, 0.0, 0.0),
    7: (-1.0078, 4.6631e-04, -6.3127e-06, 0.0, 0.0),
    8: (5.0, -1.8561e-03, 4.5206e-04, 0.0, 0.0),
    9: (-2.2813, 4.2704e-03, -6.6223e-04, 0.0, 0.0),
    10: (-4.0597, 9.816e-03, -2.4322e-04, 0.0, 0.0),
    11: (-2.5434, -2.4515e-04, 1.0771e-03, 0.0, 0.0),
    12: (3.7311, -7.4039e-04, -1.2066e-05, 0.0, 0.0),
    15: (-0.6847, 2.2304e-03, 1.4534e-04, 0.0, 0.0),
    16: (1.6474, -2.0384e-03, 1.1739e-04, 0.0, 0.0),
    19: (4.6611, 1.0319e-02, 1.0557e-03, 7.9981e-05, 1.0618e-04),
    23: (-4.3505, -2.4066e-03, 4.4175e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d11, d14, d19, d21):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.0, None),  # 1
        (87.1574, 0.6, (1.82918, 24.06)),
        (8.7187, 1.275, None),
        (0.0, 6.1, (1.91048, 31.32)),
        (0.0, 0.2, None),  # 5
        (8.1672, 1.7719, (1.59412, 67.02)),
        (-9.4161, d7, None),
        (-7.8115, 0.6, (1.68082, 55.34)),
        (2.6513, 0.2807, None),
        (3.4523, 0.9209, (1.63895, 23.27)),  # 10
        (9.7438, d11, None),
        (10.6592, 0.6415, (1.53296, 55.69)),
        (0.0, 0.2, None),
        (0.0, d14, None),  # 14: stop
        (2.9479, 2.0144, (1.53296, 55.69)),  # 15
        (-17.6503, 0.05, None),
        (15.3556, 0.8748, (1.49846, 81.54)),
        (-8.1724, 0.5, (1.82918, 24.06)),
        (7.3367, d19, None),
        (-4.0377, 0.5, (1.83945, 42.71)),  # 20
        (-33.8712, d21, None),
        (-363.2748, 1.8703, (1.53296, 55.69)),
        (-3.2499, 0.0, None),
        (0.0, 0.2, None),
        (0.0, 0.3, (1.51825, 64.14)),  # 25
        (0.0, 0.8, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
