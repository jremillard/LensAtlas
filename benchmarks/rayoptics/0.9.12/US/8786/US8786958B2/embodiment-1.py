"""US8786958B2/embodiment-1: zoom lens, 10 elements, 14.49 to 40.529 mm, f/3.64 to 5.82. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d20
    1: (14.49, 3.64041, 41.0208, 17.5987, 1.7513, 5.6647, 14.198694),
    2: (24.2337, 5.61725, None, 6.8877, 6.2454, 6.3373, 14.198045),
    3: (40.5294, 5.82446, None, 0.6, 13.2385, 8.0798, 14.196437),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 1.14496e-04, -2.63339e-06, -1.86254e-07, 8.36834e-09, -1.39484e-10, 8.35994e-13),
    4: (0.0, 3.22844e-05, -1.61516e-06, -2.58608e-07, 1.09855e-08, -1.82742e-10, 1.12056e-12),
    7: (0.0, -5.65218e-05, 2.07615e-06, -9.76031e-08, 1.35207e-09, 0.0, 0.0),
    8: (0.0, 4.73316e-05, 1.53465e-06, -8.63661e-08, 1.29651e-09, 0.0, 0.0),
    15: (0.0, 1e-04, -3.79078e-07, -2.55568e-07, 7.54488e-09, 0.0, 0.0),
    16: (0.0, 1.18051e-04, 8.72304e-07, -3.47167e-07, 8.65929e-09, 0.0, 0.0),
    17: (0.0, 2.89636e-05, 3.33635e-06, -2.98315e-08, 1.60127e-10, -1.19995e-11, 1.291e-13),
    18: (0.0, -3.29778e-06, 3.33279e-06, -6.91825e-08, 1.49414e-09, -2.5823e-11, 1.63269e-13),
}  # fmt: skip


def rows(d6, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (16.5157, 0.65, (1.91082, 35.2)),  # 1
        (8.511, 5.2588, None),
        (-16.6836, 0.4, (1.5825, 59.4)),
        (-1000.0, 0.2, None),
        (34.4351, 1.2946, (1.94595, 18)),  # 5
        (258.9052, d6, None),
        (11.9534, 2.2379, (1.772, 50)),
        (-77.3543, 1.0, None),
        (0.0, 2.1917, None),  # 9: stop
        (79.8159, 0.6364, (1.8061, 33.3)),  # 10
        (7.0348, 2.7867, (1.497, 81.6)),
        (-22.5239, 1.2, None),
        (38.6024, 1.2087, (1.53172, 48.8)),
        (-132.9927, d14, None),
        (-2019.5775, 0.5, (1.854, 40.4)),  # 15
        (13.3591, d16, None),
        (-35.4891, 1.1957, (1.54, 56)),
        (-32.1874, 0.2, None),
        (27.4599, 2.8946, (1.7495, 35)),
        (-1000.0, d20, None),  # 20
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
