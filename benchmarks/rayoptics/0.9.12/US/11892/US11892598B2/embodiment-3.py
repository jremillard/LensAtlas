"""US11892598B2/embodiment-3: miniature camera lens, 5 elements, 3.446 mm, f/2.45. RayOptics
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
STOP = 1
EPD = 3.446 / 2.45
HALF_FIELD = 43.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.032, None),  # 1: stop
    (1.731, 0.39, (1.5444, 55.82)),
    (10.143, 0.467, None),
    (-5.342, 0.479, (1.5444, 55.82)),
    (-3.272, 0.03, None),  # 5
    (-4.565, 0.497, (1.67, 19.39)),
    (-21.453, 0.26, None),
    (3.351, 0.368, (1.5444, 55.82)),
    (3.49, 0.269, None),
    (1.306, 0.767, (1.5346, 55.69)),  # 10
    (0.979, 0.498, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.285, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-7.4189, 1.5169e-01, 1.0979e-02, -1.9237e+00, 1.2722e+01, -4.8966e+01, 1.146e+02, -1.5995e+02, 1.2067e+02, -3.721e+01),
    3: (-16.158, -3.6859e-02, -4.3968e-02, -3.2466e-01, 2.6707e+00, -1.3175e+01, 3.6944e+01, -6.0391e+01, 5.3087e+01, -1.9215e+01),
    4: (2.809, -5.2848e-02, -1.877e-03, -6.5253e-01, 1.529e+00, 2.5312e+00, -2.1813e+01, 4.8258e+01, -4.8217e+01, 1.8646e+01),
    5: (-97.767, -6.2427e-01, 9.5142e-01, 2.0509e+00, -2.5484e+01, 9.1156e+01, -1.7321e+02, 1.8672e+02, -1.0794e+02, 2.6032e+01),
    6: (-95.569, -4.7575e-01, 2.301e-01, 3.9891e+00, -2.6647e+01, 8.366e+01, -1.4932e+02, 1.5444e+02, -8.6389e+01, 2.0234e+01),
    7: (-64.234, -1.163e-01, -6.2134e-02, 1.4854e-01, -2.4072e-01, 4.8416e-01, -6.1915e-01, 4.4142e-01, -1.6313e-01, 2.463e-02),
    8: (-0.71627, 9.5289e-02, -3.4285e-03, -3.1834e-01, 5.3214e-01, -5.7884e-01, 4.1799e-01, -1.8673e-01, 4.5875e-02, -4.6728e-03),
    9: (-99.0, -7.8324e-02, 5.9787e-01, -9.6877e-01, 7.8638e-01, -3.8678e-01, 1.1977e-01, -2.2746e-02, 2.4151e-03, -1.0968e-04),
    10: (-8.1077, -3.4433e-01, 2.5729e-01, -1.5623e-01, 7.549e-02, -2.4671e-02, 5.1323e-03, -6.5276e-04, 4.6427e-05, -1.419e-06),
    11: (-4.161, -1.4162e-01, 7.9899e-02, -3.2006e-02, 7.339e-03, -7.3493e-04, -2.8205e-05, 1.3783e-05, -1.1758e-06, 3.3178e-08),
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
