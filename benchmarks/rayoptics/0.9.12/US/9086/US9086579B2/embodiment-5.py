"""US9086579B2/embodiment-5: zoom lens, 6 elements, 5.401 to 20.035 mm, f/3.15 to 6.78. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15
    1: (5.4011, 3.14508, 36.3075, 12.8451, 3.7057, 3.9061, 0.394187),
    2: (10.4137, 4.43124, None, 4.9201, 9.3189, 3.3583, 0.36037),
    3: (20.0353, 6.78228, None, 0.5, 18.5889, 3.368, 0.283453),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -1.13001e-04, -2.06073e-05, 2.51378e-07, 9.96856e-08, -2.13673e-09),
    4: (0.0, -4.17298e-04, -3.98991e-05, 3.1053e-06, -7.21767e-08, 1.12822e-09),
    6: (0.0, -8.39463e-04, -2.49947e-04, 4.03088e-05, 1.72172e-06, -8.37e-07),
    7: (0.0, -8.73551e-04, -3.28184e-04, 1.13161e-04, -1.30775e-05, 1.96e-07),
    10: (0.0, 7.52171e-03, -2.00045e-03, 4.66127e-04, -5.41597e-05, -4.70996e-13),
    11: (0.0, 1.22033e-02, -1.96008e-03, 5.33271e-04, -7.13983e-05, -1.12001e-13),
    12: (0.0, -4.35499e-04, -4.70798e-05, 1.31793e-05, -9.41384e-07, 2.09468e-08),
    13: (0.0, 2.65568e-04, -1.99964e-04, 2.74468e-05, -1.52518e-06, 2.9515e-08),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-231.5611, 0.3, (1.72916, 54.7)),  # 1
        (6.0271, 1.8039, None),
        (11.9603, 1.361, (1.6069, 27)),
        (49.499, d4, None),
        (0.0, -0.2, None),  # 5: stop
        (6.0, 0.9689, (1.52996, 55.8)),
        (56.531, 0.3, None),
        (5.4805, 1.1032, (1.72916, 54.7)),
        (-139.9538, 0.5087, None),
        (-25.6909, 0.6, (1.6069, 27)),  # 10
        (4.3539, d11, None),
        (42.986, 1.6473, (1.52996, 55.8)),
        (-14.154, d13, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d15, None),  # 15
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
