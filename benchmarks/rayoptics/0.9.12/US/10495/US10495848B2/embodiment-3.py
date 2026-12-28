"""US10495848B2/embodiment-3: wide-angle lens, 6 elements, 3.413 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 3.413 / 1.8
HALF_FIELD = 45.82

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.097, None),  # 1: stop
    (2.867, 0.632, (1.544, 56.1)),
    (6.434, 0.076, None),
    (5.784, 0.585, (1.703651, 54.39)),
    (-19.549, 0.104, None),  # 5
    (-4.498, 0.355, (1.615, 25.3)),
    (-2.66, 0.133, None),
    (-1.338, 0.23, (1.615, 25.3)),
    (-12.307, 0.054, None),
    (7.619, 0.855, (1.941738, 65.31)),  # 10
    (-2.08, 0.735, None),
    (-2.248, 0.293, (1.526, 53.1)),
    (3.861855, 0.53, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.3943167, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.52209, -9.698165e-03, -4.280085e-02, -1.64849e-04, -1.5508827e-02, 3.6225052e-02, 5.000778e-03, -2.354568e-02),
    3: (14.783, -2.0307004e-01, 5.6837067e-02, -2.8811461e-02, 1.2575747e-02, 1.080109e-03, 7.44448e-04, -7.922938e-03),
    4: (17.299, -1.7613629e-01, 2.2916265e-02, 1.9032002e-02, -2.1808146e-02, 1.0307587e-02, -1.2933792e-02, -1.31419e-04),
    5: (89.429, -1.0213779e-01, -1.655669e-01, 1.6704624e-01, -5.0605005e-02, 2.91663e-03, -1.360465e-03, -5.24583e-05),
    6: (9.3352, -5.2304953e-02, -1.7469681e-01, 1.3896483e-01, 4.443431e-03, -9.718748e-03, -3.375142e-03, 7.28311e-04),
    7: (-1.6733, -3.9907713e-02, -9.1745891e-02, 8.4621358e-02, -1.690866e-02, 2.985185e-03, -2.247289e-03, 3.22087e-04),
    8: (-0.21313, -1.1859463e-02, 6.2520338e-02, 3.1429072e-02, -1.3253204e-02, -5.222581e-03, 2.560743e-03, 1.09535e-04),
    9: (10.018, -8.0160301e-02, 8.0976545e-02, -1.6988642e-02, -4.90777e-04, 1.209164e-03, -1.89521e-04, -2.67e-05),
    10: (13.75, -4.5847967e-02, 2.3423347e-02, -2.1482757e-02, 7.046562e-03, -9.22074e-04, -1.19e-05, 6.91e-05),
    11: (0.044086, 9.3102757e-02, -3.0977146e-02, 2.286535e-03, 2.60999e-04, -1.81333e-04, 9.16197e-05, 1.57e-05),
    12: (-0.5233, 9.3102757e-02, -5.6114246e-02, 2.4180761e-02, -7.293e-03, 9.38927e-04, 1.59545e-04, -3.5e-05),
    13: (-40.156, 4.0541628e-02, 7.205718e-03, -5.35376e-04, -5.16e-05, 1.1e-05, -7.48e-07, 1.86e-08),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
