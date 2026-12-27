"""US8537268B2/embodiment-10: zoom lens, 10 elements, 5.269 to 12.372 mm, f/2.07 to 2.86. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d4, d8, d15, d17, d19
    1: (5.2695, 2.06994, 45.6513, 20.6195, 4.7442, 4.2983, 3.6306, 0.882957),
    2: (8.0435, 2.39281, None, 9.0131, 4.1037, 5.6196, 5.1036, 0.877732),
    3: (12.372, 2.86402, None, 1.5, 3.0, 7.3944, 7.7983, 0.87956),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.31819, 2.4042e-04, 2.98275e-07, 2.67594e-09, 1.34408e-11, -2.46367e-20),
    5: (3.19653, -2.55826e-04, -7.46403e-06, 1.55843e-07, -9.75799e-09, 7.77587e-20),
    10: (-0.33776, -1.98834e-04, 2.3015e-06, -1.86669e-07, 4.76364e-09, 0.0),
    17: (0.0, 3.17013e-06, 4.73217e-06, -8.64215e-07, 5.82238e-08, -1.4695e-09),
}  # fmt: skip


def rows(d4, d8, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (66.278, 2.4, (1.8047, 41)),  # 1
        (7.494, 4.524, None),
        (12.809, 2.148, (1.94595, 18)),
        (17.575, d4, None),
        (12.017, 1.75, (1.80359, 40.8)),  # 5
        (863.369, 0.005, (1.56732, 42.8)),
        (863.369, 0.5, (1.8061, 33.3)),
        (14.633, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (10.721, 3.0, (1.68863, 52.8)),  # 10
        (-29.134, 0.303, None),
        (13.135, 2.057, (1.83481, 42.7)),
        (-15.287, 0.005, (1.56732, 42.8)),
        (-15.287, 0.658, (1.7552, 27.5)),
        (5.966, d15, None),  # 15
        (16.547, 2.5, (1.60602, 57.4)),
        (-73.927, d17, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d19, None),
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
