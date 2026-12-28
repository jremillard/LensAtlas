"""US9904044B2/embodiment-11: zoom lens, 18 elements, 10 to 25 mm, f/2.67 to 2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d12, d15, d17, d23, d25, d33
    1: (10.0, 2.67, 55.95, 40.75, 0.47, 0.28, 15.77, 0.38, 40.002155),
    2: (15.0, 2.68, 44.61, 20.66, 10.45, 10.39, 13.7, 2.46, 40.004628),
    3: (25.0, 2.7, 30.63, 5.78, 9.01, 26.71, 7.09, 9.06, 40.003784),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (2.25376, 2.28704e-06, -6.70875e-10, 9.77567e-13, -9.03399e-16, 4.23368e-19),
    16: (-0.803251, -9.36601e-07, 8.10468e-09, -7.98653e-11, 3.52905e-13, -5.55071e-16),
    17: (0.488557, 8.32579e-07, 3.66737e-09, -4.26926e-11, 2.26611e-13, -4.00394e-16),
}  # fmt: skip


def rows(d12, d15, d17, d23, d25, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (67.946, 2.8, (1.696797, 55.53)),  # 1
        (28.157, 13.53, None),
        (40.584, 1.89, (1.882997, 40.76)),
        (23.608, 15.83, None),
        (-78.101, 1.89, (1.834, 37.16)),  # 5
        (44.678, 8.13, None),
        (79.057, 4.47, (1.620041, 36.26)),
        (-248.175, 0.98, None),
        (91.566, 6.1, (1.548141, 45.79)),
        (-61.074, 0.94, None),  # 10
        (352.619, 1.68, (2.001, 29.13)),
        (67.819, d12, None),
        (47.93, 1.5, (2.00069, 25.46)),
        (30.99, 6.64, (1.531717, 48.84)),
        (-89.014, d15, None),  # 15
        (52.411, 6.3, (1.43875, 94.93)),
        (-52.471, d17, None),
        (0.0, 2.09, None),  # 18: stop
        (-54.033, 1.0, (1.754998, 52.32)),
        (16.76, 4.73, (1.784696, 26.29)),  # 20
        (-80.459, 0.9, None),
        (-34.77, 1.0, (1.740999, 52.64)),
        (75.109, d23, None),
        (-182.656, 2.9, (1.496999, 81.54)),
        (-32.694, d25, None),  # 25
        (31.755, 4.61, (1.43875, 94.93)),
        (-66.019, 0.47, None),
        (37.171, 3.0, (1.43875, 94.93)),
        (389.443, 1.0, (1.799516, 42.22)),
        (23.611, 3.0, None),  # 30
        (28.993, 7.27, (1.43875, 94.93)),
        (-22.987, 0.8, (1.92286, 18.9)),
        (-40.782, d33, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
