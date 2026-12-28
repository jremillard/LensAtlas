"""US10162155B2/embodiment-2: wide-angle lens, 5 elements, 3.009 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.009 / 1.7
HALF_FIELD = 52.5007

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.54304371, 0.68, (1.636, 23.89)),  # 1
    (100.0, 0.551, None),
    (0.0, 0.113, None),  # 3: stop
    (16.40354334, 0.822, (1.545, 55.96)),
    (-4.200216669, 0.1, None),  # 5
    (-6.922558738, 0.35, (1.642, 22.46)),
    (-10.48681732, 0.302, None),
    (-2.480446156, 1.054, (1.545, 55.96)),
    (-1.109227933, 0.1, None),
    (1.446365148, 0.596, (1.584, 29.88)),  # 10
    (0.81066132, 0.732, None),
    (0.0, 0.345, (1.517, 64.13)),
    (0.0, 0.555, None),
    (0.0, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (13.95787, 3.061326e-02, -1.234358e-02, 1.02519e-02, -5.279097e-03, 1.598266e-03, -2.43105e-04, 1.428294e-05, 0.0, 0.0),
    2: (-0.0001994581, 5.036655e-02, 5.942276e-03, -3.23536e-02, 3.115199e-02, -1.313256e-02, 2.504598e-03, -1.701975e-04, 0.0, 0.0),
    4: (-90.0, -6.915344e-02, 3.957577e-01, -2.092311e+00, 6.385245e+00, -1.143309e+01, 1.082129e+01, -4.241636e+00, 0.0, 0.0),
    5: (-0.7032157, -1.203733e-01, -1.309278e-01, -3.987683e-01, 1.866729e+00, -2.706876e+00, 1.730225e+00, -4.252315e-01, 0.0, 0.0),
    6: (-45.61629, 1.513314e-02, -8.025813e-01, 8.021481e-01, 4.376162e-01, -1.40779e+00, 9.562987e-01, -2.103187e-01, 0.0, 0.0),
    7: (-90.0, 2.019409e-01, -6.730876e-01, 8.938027e-01, -6.882684e-01, 3.105279e-01, -7.961701e-02, 9.412693e-03, 0.0, 0.0),
    8: (-47.03634, -1.300848e-02, 1.135468e-01, -2.515987e-01, 2.426419e-01, -1.217067e-01, 3.036839e-02, -2.94346e-03, 3.563326e-05, -1.358171e-05),
    9: (-1.458589, 7.26341e-02, -1.302911e-01, 1.443657e-01, -1.139805e-01, 5.697498e-02, -1.647055e-02, 2.666532e-03, -2.254766e-04, 7.798246e-06),
    10: (-6.70809, 1.426567e-02, -7.350377e-02, 4.885156e-02, -2.0113e-02, 5.716857e-03, -1.103635e-03, 1.346633e-04, -9.181748e-06, 2.637471e-07),
    11: (-3.295354, -2.268671e-02, -1.901703e-02, 1.570661e-02, -5.990225e-03, 1.362229e-03, -1.933345e-04, 1.67271e-05, -8.055999e-07, 1.6532e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
