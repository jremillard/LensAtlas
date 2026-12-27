"""US12181640B2/embodiment-2: miniature camera lens, 8 elements, 7.681 mm, f/1.97. RayOptics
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
EPD = 7.681 / 1.97
HALF_FIELD = 42.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.675, None),  # 1: stop
    (2.878, 0.996, (1.5444, 55.82)),
    (12.912, 0.051, None),
    (7.593, 0.219, (1.661, 20.53)),
    (4.303, 0.305, None),  # 5
    (8.806, 0.377, (1.5444, 55.82)),
    (13.661, 0.424, None),
    (-13.641, 0.549, (1.5444, 55.82)),
    (-13.877, 0.236, None),
    (433.551, 0.279, (1.67, 19.39)),  # 10
    (1302.288, 0.369, None),
    (-20.871, 0.335, (1.5876, 29.04)),
    (-18.883, 0.743, None),
    (3.156, 0.743, (1.5444, 55.82)),
    (4.174, 1.228, None),  # 15
    (-11.056, 0.842, (1.5346, 55.69)),
    (5.992, 0.285, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.576, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.27664, 7.9158e-04, -1.7741e-03, 5.269e-03, -6.1163e-03, 3.9298e-03, -1.5221e-03, 3.5189e-04, -4.4861e-05, 2.423e-06),
    3: (6.4365, -9.0276e-03, 1.4585e-02, -1.9206e-02, 1.6132e-02, -8.7582e-03, 3.0739e-03, -6.7587e-04, 8.451e-05, -4.573e-06),
    4: (5.8378, -1.2657e-02, 2.3764e-02, -3.5347e-02, 3.3705e-02, -2.0122e-02, 7.6693e-03, -1.8141e-03, 2.4198e-04, -1.3841e-05),
    5: (-6.973, 6.5631e-03, 2.0367e-02, -4.414e-02, 5.496e-02, -4.1577e-02, 1.9751e-02, -5.7235e-03, 9.2325e-04, -6.335e-05),
    6: (6.2092, -3.9119e-03, 2.2272e-03, -7.4167e-03, 1.1354e-02, -1.0267e-02, 5.8416e-03, -1.9628e-03, 3.5873e-04, -2.719e-05),
    7: (53.712, -9.7379e-03, 3.6393e-03, -7.7528e-03, 7.4487e-03, -4.9277e-03, 2.2404e-03, -6.2889e-04, 9.4902e-05, -5.2234e-06),
    8: (17.748, -1.7278e-02, -8.9801e-04, 1.2514e-03, -3.0485e-03, 1.3874e-03, 1.8065e-04, -3.6408e-04, 1.196e-04, -1.3017e-05),
    9: (35.156, -1.8048e-02, -1.693e-02, 2.9762e-02, -2.8551e-02, 1.6896e-02, -6.2494e-03, 1.4051e-03, -1.752e-04, 9.3346e-06),
    10: (-999.72, -5.9699e-03, -5.5234e-02, 6.287e-02, -4.4976e-02, 2.1774e-02, -6.9292e-03, 1.3683e-03, -1.515e-04, 7.1954e-06),
    11: (1000.0, 1.0432e-02, -4.6739e-02, 3.7142e-02, -1.9646e-02, 7.156e-03, -1.7383e-03, 2.6398e-04, -2.2605e-05, 8.4352e-07),
    12: (20.053, 1.7751e-02, -1.2631e-02, 4.182e-03, -1.2138e-03, 2.4113e-04, -2.9068e-05, 1.6282e-06, -3.613e-08, 3.1067e-09),
    13: (-492.02, -1.9833e-02, 7.1499e-03, -1.9374e-03, 2.5643e-04, -5.3947e-06, -2.719e-06, 3.5842e-07, -1.9298e-08, 4.0783e-10),
    14: (-6.0354, -2.6108e-03, -3.6832e-03, 6.1838e-04, -5.6316e-05, 2.9292e-06, -2.5193e-08, -5.8813e-09, 2.9154e-10, -4.3314e-12),
    15: (-2.2228, -7.3552e-04, -4.4379e-03, 9.6919e-04, -1.2444e-04, 1.0171e-05, -5.1951e-07, 1.5859e-08, -2.6218e-10, 1.7906e-12),
    16: (-84.165, -3.2477e-02, 6.3963e-03, -8.342e-04, 7.5447e-05, -4.5352e-06, 1.7627e-07, -4.2581e-09, 5.8305e-11, -3.4719e-13),
    17: (-9.0064, -2.254e-02, 3.5235e-03, -4.4659e-04, 4.201e-05, -2.6488e-06, 1.0615e-07, -2.5867e-09, 3.501e-11, -2.023e-13),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
