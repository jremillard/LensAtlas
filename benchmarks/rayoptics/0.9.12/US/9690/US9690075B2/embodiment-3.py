"""US9690075B2/embodiment-3: miniature camera lens, 6 elements, 4.579 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 4.579 / 1.8
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.36005, None),  # 1: stop
    (2.30913, 0.901951, (1.565, 58)),
    (6.61404, 0.65117, None),
    (-7.00422, 0.23, (1.65, 21.4)),
    (21.66077, 0.079932, None),  # 5
    (4.24051, 0.530353, (1.565, 58)),
    (9.55033, 0.338364, None),
    (3.34787, 0.36476, (1.583, 30.2)),
    (3.40754, 0.344882, None),
    (6.58791, 0.715764, (1.53, 55.8)),  # 10
    (-1.42353, 0.308903, None),
    (-4.11451, 0.381336, (1.535, 55.7)),
    (1.44647, 0.7, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.263746, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-6.67248, 6.70817e-02, -2.51877e-02, 1.07147e-02, -2.47197e-03, 0.0, 0.0),
    3: (3.664138, -3.21951e-03, -8.35557e-03, 3.18708e-03, -2.48168e-03, 0.0, 0.0),
    4: (14.828409, -1.67293e-02, -2.58391e-02, 1.0598e-02, -1.20429e-03, 0.0, 0.0),
    5: (-49.999736, -3.57695e-02, -1.0385e-04, 1.47975e-03, 1.49675e-03, 0.0, 0.0),
    6: (-26.507133, -8.05324e-03, -1.64556e-03, -4.60149e-04, 1.07245e-05, 0.0, 0.0),
    7: (-50.0, -2.46949e-02, -3.89981e-04, -4.20092e-04, -2.02169e-04, 0.0, 0.0),
    8: (-7.9452, -1.75019e-02, 3.00518e-04, -4.5046e-04, -1.47442e-04, 0.0, 0.0),
    9: (-11.23503, -2.69778e-02, -6.25681e-04, -1.59611e-05, -2.67964e-05, 0.0, 0.0),
    10: (0.175257, -3.16741e-02, -2.91947e-03, -2.98554e-04, 1.38788e-04, 4.15319e-05, -1.1139e-05),
    11: (-5.510902, -4.43712e-03, -1.15007e-03, -1.91341e-04, 2.53694e-05, 1.37306e-05, -1.36417e-06),
    12: (0.64078, -1.13742e-03, -5.8921e-03, 6.42119e-04, 6.9362e-05, -9.97836e-07, -7.19271e-07),
    13: (-9.111766, -1.48195e-02, 5.53028e-04, -4.42995e-05, -1.66606e-06, 4.52906e-08, 1.43494e-09),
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
