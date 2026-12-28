"""US11372213B2/embodiment-4: miniature camera lens, 5 elements, 3.171 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.171 / 2.2
HALF_FIELD = 37.9975

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.182, None),  # 1: stop
    (1.429, 0.428, (1.5439, 55.95)),
    (5.325, 0.036, None),
    (3.563, 0.23, (1.651, 21.49)),
    (2.107, 0.265, None),  # 5
    (4.725, 0.331, (1.651, 21.49)),
    (2.376, 0.114, None),
    (25.925, 0.808, (1.5439, 55.95)),
    (-0.738, 0.091, None),
    (9.281, 0.33, (1.5352, 56.12)),  # 10
    (0.774, 0.43, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.827, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.485696, 4.19471e-02, -2.05659e-02, -7.62465e-01, 2.81361e+00, -4.5721e+00, 1.85491e+00, 1.1505e+00),
    3: (36.3191, -5.61226e-01, 1.28032e+00, 1.64959e+00, -1.30579e+01, 2.00072e+01, -1.03387e+01, 1.02755e+00),
    4: (3.64624, -6.85592e-01, 1.70312e+00, 2.61341e+00, -1.74267e+01, 2.57184e+01, -1.1598e+01, -8.34303e-01),
    5: (3.024, -2.76772e-01, 4.80198e-01, 3.63497e+00, -1.45954e+01, 2.11818e+01, -1.12991e+01, 2.38537e-02),
    6: (20.9058, -4.88528e-01, 4.684e-01, -1.60907e+00, 8.49176e+00, -2.03671e+01, 2.41695e+01, -1.1586e+01),
    7: (4.36258, -3.7005e-01, -1.63949e-01, 8.67336e-01, -1.15777e+00, 3.80671e-01, 3.89324e-01, -3.27186e-01),
    8: (-90.0, 1.01583e-01, -5.62869e-01, 1.08332e+00, -1.14619e+00, 6.32621e-01, -1.42048e-01, -1.12563e-02),
    9: (-4.6877, -3.19391e-01, 5.24033e-01, -7.86298e-01, 9.60246e-01, -7.19308e-01, 3.11685e-01, -5.87959e-02),
    10: (3.74176, -3.27419e-01, 6.27707e-02, 1.89331e-01, -2.22939e-01, 1.01986e-01, -1.70194e-02, 2.11454e-04),
    11: (-6.12468, -2.2754e-01, 1.7459e-01, -9.32551e-02, 3.11858e-02, -6.38807e-03, 7.15349e-04, -3.44102e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
