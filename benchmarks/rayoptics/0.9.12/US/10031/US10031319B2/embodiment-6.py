"""US10031319B2/embodiment-6: miniature camera lens, 6 elements, 3.225 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.225 / 1.2
HALF_FIELD = 37.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.31185772, 7.502, (1.661, 20.4)),  # 1
    (7.463590564, 5.278, None),
    (83.06630897, 1.268, (1.565, 58)),
    (3.895236001, 3.078, None),
    (29.67245586, 15.771, (1.661, 20.4)),  # 5
    (10.28422833, 0.445, None),
    (0.0, -0.395, None),  # 7: stop
    (7.569163454, 4.107, (1.565, 58)),
    (-6.459440511, 2.168, None),
    (7.958298001, 7.923, (1.565, 58)),  # 10
    (-15.62497503, 0.424, None),
    (11.57798646, 1.088, (1.607, 26.6)),
    (7.179551234, 0.45, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 0.043, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.02454951, 4.17971e-05, -1.57375e-07, 5.716278e-10, -5.736341e-12),
    2: (-0.3675013, 3.904135e-04, -1.65558e-06, -1.108715e-08, 9.177271e-11),
    3: (48.37454, 1.855671e-06, -3.827298e-07, 1.73088e-09, 1.968384e-10),
    4: (-1.340629, 5.97966e-04, 1.766548e-05, 3.197844e-08, -1.108824e-08),
    5: (-29.61382, -3.751922e-04, -6.171281e-07, -1.748656e-07, -1.905137e-08),
    6: (-33.23318, 2.137938e-03, -9.820087e-05, 3.9927e-07, 2.746124e-07),
    8: (-17.69298, 2.398557e-03, -1.802233e-04, 3.500377e-06, 8.176164e-08),
    9: (0.4582609, 9.582553e-04, -4.12374e-05, 1.642442e-06, -6.905582e-08),
    10: (-1.075606, 9.082603e-04, -4.079009e-05, 1.525297e-06, -4.032515e-08),
    11: (8.662679, 2.230223e-03, -1.620592e-04, -3.323095e-05, 2.387815e-06),
    12: (-48.56837, -3.215774e-03, 1.495148e-05, -2.106397e-04, 1.809508e-05),
    13: (2.327291, -1.08574e-02, -1.211607e-04, -3.431911e-05, 8.619341e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
