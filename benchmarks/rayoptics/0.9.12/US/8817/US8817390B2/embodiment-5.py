"""US8817390B2/embodiment-5: miniature camera lens, 4 elements, 2.146 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.146 / 2.44
HALF_FIELD = 36.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.0275, None),  # 1: stop
    (1.6, 0.5508, (1.534622, 56.1603)),
    (-1.3657, 0.2228, None),
    (-0.7623, 0.27, (1.635489, 23.9114)),
    (-2.0766, 0.1294, None),  # 5
    (-3.1254, 0.5052, (1.534622, 56.1603)),
    (-0.5, 0.0675, None),
    (-93.0, 0.3, (1.534622, 56.1603)),
    (0.5806, 0.28, None),
    (0.0, 0.3, (1.514798, 54.1983)),  # 10
    (0.0, 0.385, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.95, -2.783e-01, 9.745e-02, -3.178e+00, -2.582e+00, 0.0, 0.0, 0.0),
    3: (-10.4, -9.113e-01, -5.991e-01, 5.714e+00, -1.313e+01, 4.448e+00, 0.0, 0.0),
    4: (0.2, 3.014e-01, -3.798e+00, 3.832e+01, -1.103e+02, 1.21e+02, 0.0, 0.0),
    5: (-5.5, -1.202e-01, 1.627e+00, -1.24e+01, 4.647e+01, -8.021e+01, 5.04e+01, 0.0),
    6: (14.2, -8.86e-02, 1.798e+00, -1.046e+01, 2.359e+01, -2.476e+01, 1.219e+01, -3.28e+00),
    7: (-3.83, -5.646e-01, 2.368e+00, -7.006e+00, 1.201e+01, -8.972e+00, -3.039e-01, 3.857e+00),
    8: (0.0, -1.39e-01, -7.682e-01, 1.447e+00, -9.301e-01, 0.0, 0.0, 0.0),
    9: (-6.2, -5.009e-01, 8.97e-01, -1.664e+00, 2.156e+00, -1.73e+00, 7.515e-01, -1.367e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
