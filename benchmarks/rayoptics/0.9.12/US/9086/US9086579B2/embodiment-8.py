"""US9086579B2/embodiment-8: zoom lens, 6 elements, 6.002 to 22.293 mm, f/3.11 to 6.8. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d14
    1: (6.0016, 3.10505, 32.5816, 13.3496, 3.6863, 4.014, 0.410068),
    2: (11.4802, 4.45564, None, 5.7712, 10.0043, 2.8245, 0.379119),
    3: (22.2933, 6.80298, None, 0.8687, 19.2427, 2.9576, 0.439133),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -2.384e-04, 1.71303e-05, -5.54893e-06, 7.87052e-07, -6.73767e-08, 2.9188e-09, -4.91493e-11),
    4: (0.0, -3.90787e-04, -7.67537e-06, -8.52023e-07, 2.35459e-08, 4.02422e-11, 0.0, 0.0),
    9: (0.0, 6.69846e-04, -6.79852e-04, -8.09526e-05, 3.38044e-05, -6.0983e-06, 0.0, 0.0),
    10: (0.0, 6.26912e-03, -8.32267e-04, 8.91364e-05, -2.13792e-05, 0.0, 0.0, 0.0),
    11: (0.0, -7.32515e-05, 2.79056e-05, 3.38574e-06, -2.1214e-07, 3.63755e-09, 0.0, 0.0),
    12: (0.0, 2.92013e-04, -1.28032e-05, 6.67886e-06, -3.12278e-07, 4.49423e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (2000.0, 0.3, (1.72916, 54.7)),  # 1
        (6.0425, 1.2, None),
        (7.5862, 1.6267, (1.6069, 27)),
        (17.439, d4, None),
        (0.0, -0.2, None),  # 5: stop
        (5.1333, 2.1187, (1.883, 40.8)),
        (-9.2255, 0.8961, (1.78472, 25.7)),
        (5.8614, 0.3752, None),
        (3.9068, 0.8, (1.52996, 55.8)),
        (4.0809, d10, None),  # 10
        (482.8647, 1.6733, (1.52996, 55.8)),
        (-10.2713, d12, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d14, None),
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
