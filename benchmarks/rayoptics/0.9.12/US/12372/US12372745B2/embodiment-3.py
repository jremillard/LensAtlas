"""US12372745B2/embodiment-3: wide-angle lens, 5 elements, 1.911 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 1.911 / 2.4
HALF_FIELD = 56.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.438, 0.35, (1.71, 55.79)),  # 1
    (2.646, 0.361, None),
    (0.0, -0.004, None),  # 3: stop
    (4.432, 0.938, (1.544, 56.114)),
    (-0.885, 0.1, None),  # 5
    (18.08, 0.24, (1.661, 20.37)),
    (1.707, 0.322, None),
    (-2.408, 0.702, (1.544, 56.114)),
    (-0.955, 0.1, None),
    (0.746, 0.3, (1.534, 55.771)),  # 10
    (0.515, 0.503, None),
    (0.0, 0.212, (1.517, 64.167)),
    (0.0, 0.477, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (99.0, 3.513e-01, -4.4795e-01, 1.0468e+00, -2.1381e+00, 3.2175e+00, -3.0947e+00, 1.7622e+00, -5.3973e-01, 6.8381e-02),
    2: (3.1465, 6.0323e-01, -4.7255e-01, 2.1345e+00, -6.6431e+00, 1.9857e+01, 8.0468e-01, -1.2081e+02, 2.2102e+02, -1.2526e+02),
    4: (-2.9314, -4.3222e-02, 2.1193e+00, -9.1514e+01, 1.9314e+03, -2.3516e+04, 1.689e+05, -7.0441e+05, 1.5694e+06, -1.4373e+06),
    5: (-2.8919, -1.7467e-01, -1.329e+00, 6.0211e+00, -1.2312e+01, 1.8898e+00, 2.9054e+01, -3.2104e+01, -1.1937e+01, 2.2973e+01),
    6: (-99.0, -1.1311e-02, -2.2122e+00, 1.1062e+01, -3.1598e+01, 6.0685e+01, -8.36e+01, 8.1234e+01, -4.977e+01, 1.4001e+01),
    7: (-6.1776, -3.1107e-02, -8.7985e-01, 3.7192e+00, -7.9032e+00, 1.0394e+01, -8.7861e+00, 4.6565e+00, -1.4096e+00, 1.8578e-01),
    8: (-40.718, 3.4367e-02, 1.7748e-02, -5.1562e-01, 1.6593e+00, -2.3453e+00, 1.7998e+00, -7.7268e-01, 1.7066e-01, -1.4582e-02),
    9: (-1.3932, 4.1581e-03, 4.6919e-02, -2.2599e-01, 3.7035e-01, -2.2619e-01, 8.8616e-02, -4.1032e-02, 1.4406e-02, -1.97e-03),
    10: (-2.7149, -1.6653e-01, -4.1495e-01, 7.2054e-01, -5.4875e-01, 2.3948e-01, -6.3234e-02, 1.0011e-02, -8.7756e-04, 3.2832e-05),
    11: (-1.4039, -7.4216e-01, 7.3272e-01, -5.199e-01, 2.7078e-01, -1.0045e-01, 2.5189e-02, -3.9956e-03, 3.5845e-04, -1.3777e-05),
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
