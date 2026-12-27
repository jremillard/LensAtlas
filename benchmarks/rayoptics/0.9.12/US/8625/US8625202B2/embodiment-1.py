"""US8625202B2/embodiment-1: zoom lens, 11 elements, 14.6 to 40.83 mm, f/3.6 to 5.67. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d8, d11, d16, d20, d22
    1: (14.5995, 3.60125, 39.6692, 0.8029, 10.8177, 8.0384, 4.378, 0.8166, 15.062993),
    2: (24.4203, 5.22929, None, 5.5026, 6.1193, 4.1859, 7.4424, 1.6035, 15.051643),
    3: (40.8301, 5.66532, None, 9.6985, 1.9271, 0.7306, 11.6594, 0.838, 15.03325),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -2.053e-05, -1.05378e-07, 1.38283e-10, -1.86247e-12, -4.27288e-15),
    5: (0.0, -1.55763e-05, -2.60913e-07, 1.97249e-08, -3.50189e-10, 2.04222e-12),
    6: (0.0, -2.11629e-04, -4.41843e-07, -2.11013e-07, 6.43873e-09, -1.12806e-10),
    12: (0.0, -6.15501e-05, 1.5277e-06, -7.65651e-08, 1.04526e-09, 7.11156e-12),
    13: (0.0, 8.70527e-05, 2.69854e-06, -1.38294e-07, 2.33842e-09, 0.0),
    17: (0.0, -2.95589e-04, 3.06843e-06, -1.12097e-07, 2.73955e-09, -3.24392e-11),
    18: (0.0, -2.4196e-04, 6.57528e-07, 2.2609e-08, -4.49845e-10, 0.0),
}  # fmt: skip


def rows(d4, d8, d11, d16, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (58.5531, 0.9, (1.84666, 23.8)),  # 1
        (23.1785, 0.4574, None),
        (15.1989, 6.0005, (1.75234, 51.5)),
        (-322.2588, d4, None),
        (-298.4173, 0.5, (1.883, 40.8)),  # 5
        (7.1898, 2.7052, None),
        (11.1907, 1.7429, (1.94595, 18)),
        (16.1135, d8, None),
        (56.4709, 1.0783, (1.79883, 25.1)),
        (-146.6867, 1.0, None),  # 10
        (0.0, d11, None),  # 11: stop
        (11.3876, 3.1943, (1.63818, 59.2)),
        (-29.1157, 0.1068, None),
        (18.6917, 2.0271, (1.70394, 55.7)),
        (-101.438, 0.5, (1.83173, 28.3)),  # 15
        (8.7202, d16, None),
        (-40.2917, 0.6858, (1.82314, 31.1)),
        (-303.0634, 0.2, None),
        (2331.7542, 2.9779, (1.63625, 57)),
        (-17.2414, d20, None),  # 20
        (600.0, 0.7, (1.84666, 23.8)),
        (600.0, d22, None),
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
