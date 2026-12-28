"""US9482847B1/embodiment-1: miniature camera lens, 6 elements, 5.291 mm, f/1.4. RayOptics 0.9.12.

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
EPD = 5.291 / 1.4
HALF_FIELD = 36.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.255231799, 0.606, (1.565, 58)),  # 1
    (71.19250307, 0.048, None),
    (0.0, 0.779, None),  # 3: stop
    (6.079083591, 0.457, (1.65, 21.4)),
    (2.866583348, 0.556, None),  # 5
    (10.20200107, 2.014, (1.565, 58)),
    (-2.869444336, 0.494, None),
    (-1.06118402, 0.628, (1.565, 58)),
    (-1.641745207, 0.05, None),
    (2.301213082, 1.095, (1.565, 58)),  # 10
    (5.617314102, 0.986, None),
    (-3.175614787, 0.479, (1.583, 30.2)),
    (-28.20027299, 0.3, None),
    (0.0, 0.2, (1.517, 64.13)),
    (0.0, 0.271, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (2.63542, -1.929774e-03, 1.05934e-04, -6.252834e-05, -1.162103e-06, 0.0, 0.0),
    2: (-44.57762, 6.768194e-04, 1.070392e-03, -2.356378e-04, 3.5982e-05, 0.0, 0.0),
    4: (-46.04555, -1.480874e-02, -2.201509e-03, 9.922395e-04, -2.06067e-04, 0.0, 0.0),
    5: (-6.932651, -9.429077e-03, 1.285035e-03, -2.588209e-04, 4.991796e-06, 0.0, 0.0),
    6: (-50.0, -2.913443e-03, -7.601389e-04, 1.404797e-04, -5.568198e-05, 0.0, 0.0),
    7: (-3.076359, -1.258237e-02, 2.237482e-03, 1.225744e-04, -3.42043e-05, 0.0, 0.0),
    8: (-2.756657, -2.569286e-03, 4.972677e-04, 2.493365e-04, -3.335771e-05, 0.0, 0.0),
    9: (-3.279453, -6.96965e-03, -1.216002e-04, 1.617237e-05, -3.93832e-06, 0.0, 0.0),
    10: (-5.716761, -6.411949e-03, -5.364741e-04, -4.025565e-05, 1.545342e-05, -2.219056e-07, -3.868807e-08),
    11: (-23.85377, -2.01907e-02, -4.749095e-04, 3.458499e-04, -3.21501e-05, 2.3738e-06, -1.041595e-07),
    12: (-0.227742, -1.868726e-03, 1.280191e-03, -3.395867e-05, 6.555775e-06, -9.169562e-07, 2.985638e-08),
    13: (22.51364, 9.919009e-03, 1.320671e-03, -6.754709e-04, 8.735977e-05, -4.931073e-06, 1.025356e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
