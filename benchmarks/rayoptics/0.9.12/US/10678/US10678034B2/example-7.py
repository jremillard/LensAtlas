"""US10678034B2/example-7: zoom lens, 18 elements, 16.4 to 34 mm, f/2.89 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d13, d16, d21, d24, d32
    1: (16.4, 2.89, 54.1, 26.014, 6.348, 3.0, 3.47, 14.768, 27.2),
    2: (23.5, 2.89, None, 8.0, 17.201, 10.164, 4.52, 4.813, 36.102),
    3: (34.0, 2.88, None, 3.463, 6.207, 25.693, 2.0, 1.2, 42.239),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 7.17332e-07, 5.06827e-10, -3.44033e-12, 4.39234e-15),
    2: (-1.0, 2.76313e-06, 5.96322e-09, 1.96762e-11, -9.83208e-14),
    3: (0.0, -3.91032e-06, 1.30563e-09, 7.32124e-12, -8.19441e-14),
    24: (0.0, -1.84007e-06, -1.52537e-09, 3.88829e-11, -1.13936e-13),
    32: (0.0, 1.32449e-05, 9.9852e-09, -1.19528e-11, 7.08648e-14),
}  # fmt: skip


def rows(d8, d13, d16, d21, d24, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (200.42947, 3.0, (1.7669, 46.9)),  # 1
        (17.07497, 11.709, None),
        (-200.0, 1.7, (1.7669, 46.9)),
        (109.91543, 1.9, None),
        (-693.49354, 1.7, (1.497, 81.7)),  # 5
        (49.25847, 1.2, None),
        (50.08128, 4.923, (1.7552, 27.6)),
        (-295.1227, d8, None),
        (56.93713, 4.745, (1.64769, 33.7)),
        (-156.65949, 0.1, None),  # 10
        (47.36415, 1.0, (1.84666, 23.8)),
        (21.40251, 4.835, (1.60342, 38)),
        (47.99942, d13, None),
        (45.23118, 6.615, (1.497, 81.7)),
        (-36.27556, 1.4, (1.84666, 23.8)),  # 15
        (-49.0212, d16, None),
        (0.0, 3.263, None),  # 17: stop
        (-34.76577, 1.3, (1.90366, 31.3)),
        (-208.11349, 0.1, None),
        (1901.4719, 3.098, (1.84666, 23.8)),  # 20
        (-49.48608, d21, None),
        (-126.18353, 1.3, (1.804, 46.6)),
        (29.00114, 3.536, (1.80518, 25.4)),
        (83.38799, d24, None),
        (32.33148, 7.547, (1.497, 81.7)),  # 25
        (-47.61976, 0.1, None),
        (54.51882, 7.863, (1.497, 81.7)),
        (-28.0, 1.5, (1.7495, 35.2)),
        (206.0499, 0.5, None),
        (66.17138, 6.083, (1.497, 81.7)),  # 30
        (-60.0, 2.0, (1.8061, 41)),
        (861.15398, d32, None),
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
