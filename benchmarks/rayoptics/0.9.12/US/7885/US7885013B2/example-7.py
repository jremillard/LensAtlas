"""US7885013B2/example-7: zoom lens, 9 elements, 5.11 to 49.06 mm, f/3.27 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d11, d14, d16
    1: (5.11, 3.27, 40.085, 0.18, 16.03, 0.11, 3.03, 4.01),
    2: (8.74, 4.16, 23.705, 3.42, 12.06, 0.21, 7.84, 3.4),
    3: (15.91, 5.05, 13.355, 8.11, 8.4, 0.32, 11.83, 3.34),
    4: (28.38, 5.7, 7.665, 12.68, 5.72, 0.28, 15.27, 3.16),
    5: (49.06, 6.0, 4.49, 16.18, 1.74, 0.26, 16.48, 3.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 7.4444e-06, -8.33092e-09, -3.71821e-11, 2.91551e-13),
    4: (9.661, -4.32718e-05, -6.38714e-07, 1.71954e-08, -9.58527e-11),
    5: (0.42, 4.73224e-05, 4.90359e-06, -3.23846e-07, -8.16179e-09),
    8: (-1.493, -3.78547e-04, -4.88735e-06, 4.57516e-07, -1.06817e-08),
    10: (1.107, -1.22603e-03, -4.54873e-05, -1.89979e-06, -8.94718e-08),
    11: (-5.742, 2.69445e-04, -1.08481e-05, -9.14413e-07, 1.47216e-07),
    15: (0.0, 7.97694e-05, -1.04934e-06, 0.0, 0.0),
    16: (0.0, 1.25993e-04, -1.93046e-06, 1.76452e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d11, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.246, 0.8, (2.0017, 20.64)),  # 1
        (17.504, 3.62, (1.7725, 49.6)),
        (-153.282, d3, None),
        (-305.214, 0.8, (1.83481, 42.71)),
        (6.969, 2.49, None),  # 5
        (-113.524, 1.41, (2.10225, 16.79)),
        (-17.342, 0.8, (1.83481, 42.71)),
        (47.705, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (5.785, 2.49, (1.6935, 53.21)),  # 10
        (-18.928, d11, None),
        (5.454, 1.46, (1.497, 81.54)),
        (39.519, 0.75, (2.0033, 28.27)),
        (3.569, d14, None),
        (23.547, 2.89, (1.7433, 49.33)),  # 15
        (-15.63, d16, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),  # 20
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
