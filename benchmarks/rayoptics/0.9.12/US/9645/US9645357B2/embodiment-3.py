"""US9645357B2/embodiment-3: miniature camera lens, 6 elements, 4.572 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 4.572 / 1.6
HALF_FIELD = 40.007

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.028, None),  # 1: stop
    (3.349506148, 0.586, (1.565, 54.5)),
    (-14.1944866, 0.112, None),
    (3.513736031, 0.23, (1.632, 23.4)),
    (2.273980151, 0.792, None),  # 5
    (-2.937749329, 0.23, (1.632, 23.4)),
    (-5.485288445, 0.05, None),
    (8.951329782, 0.598, (1.565, 58)),
    (-10.24098253, 0.122, None),
    (-7.555047552, 2.524, (1.565, 58)),  # 10
    (-1.363895967, 0.05, None),
    (3.712790699, 0.825, (1.583, 30.2)),
    (1.022774784, 1.0, None),
    (0.0, 0.2, (1.517, 64.13)),
    (0.0, 0.376, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.081869, 4.039353e-03, 6.769369e-04, -7.540334e-04, 3.718752e-04, 0.0, 0.0),
    3: (50.0, 3.159991e-02, -1.04561e-02, 2.526804e-03, 6.638899e-05, 0.0, 0.0),
    4: (-22.37089, -1.401848e-03, -5.797617e-03, 4.742299e-04, 5.740184e-04, 0.0, 0.0),
    5: (-9.38738, -1.160741e-02, -4.928753e-03, -1.070303e-03, 3.618635e-04, 0.0, 0.0),
    6: (-6.242281, -3.090551e-03, -6.399425e-03, -3.618382e-03, 8.294388e-05, 0.0, 0.0),
    7: (4.540183, 3.461925e-02, -4.887575e-04, -1.159724e-04, -7.67556e-05, 0.0, 0.0),
    8: (-50.0, -2.42835e-02, 5.012202e-03, -4.24391e-04, 9.955141e-06, 0.0, 0.0),
    9: (21.4547, -3.214974e-02, 1.288848e-03, 6.045645e-04, 1.602566e-04, 0.0, 0.0),
    10: (7.838327, -8.409155e-03, -5.700005e-04, 9.756202e-04, 2.050466e-04, -8.26664e-05, 6.502298e-06),
    11: (-3.404911, -1.617007e-02, 8.681852e-04, 2.760201e-05, -3.558195e-05, 4.063189e-06, -3.122875e-08),
    12: (-32.43002, -5.505504e-03, -3.218603e-03, 4.274671e-04, -4.483038e-06, -1.113874e-06, 9.7553e-10),
    13: (-4.071112, -8.140907e-03, 1.10733e-04, 3.597533e-05, -5.224011e-06, 2.134032e-07, -3.32753e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
