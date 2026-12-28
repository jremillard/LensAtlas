"""US11782241B2/table-3: miniature camera lens, 8 elements, 5.789 mm, f/1.666. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.789 / 1.666
HALF_FIELD = 39.331

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.863, 0.472, (1.546, 56.093)),  # 1
    (2.903, 0.117, None),
    (2.897, 0.746, (1.546, 56.093)),
    (-136.349, 0.095, None),
    (9.232, 0.27, (1.678, 19.236)),  # 5: stop
    (4.147, 0.543, None),
    (-44.273, 0.578, (1.546, 56.093)),
    (-6.791, 0.04, None),
    (-6.753, 0.305, (1.678, 19.236)),
    (-9.137, 0.465, None),  # 10
    (5.322, 0.47, (1.546, 56.093)),
    (6.039, 0.516, None),
    (5.419, 0.889, (1.546, 56.093)),
    (4.474, 0.176, None),
    (2.024, 0.472, (1.546, 56.093)),  # 15
    (1.511, 0.299, None),
    (0.0, 0.11, (1.518, 64.197)),
    (0.0, 0.81, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.911811, -7.664e-03, -4.69e-04, -8.703e-03, 1.266e-02, -1.0188e-02, 4.7184e-03, -1.246e-03, 1.748e-04, -1.01e-05),
    2: (-11.13341, 3.40897e-02, -6.4952e-02, 4.97543e-02, -3.353e-02, 1.8615e-02, -6.77e-03, 1.452e-03, -1.68e-04, 8.067e-06),
    3: (-1.123851, -1.169e-03, -2.6759e-02, 1.93194e-02, -1.3779e-02, 9.2721e-03, -3.237e-03, 4.189e-04, 2.215e-05, -7.46e-06),
    4: (30.283075, 1.30257e-02, -5.2002e-02, 6.70289e-02, -6.1993e-02, 4.25311e-02, -2.0085e-02, 6.0277e-03, -1.028e-03, 7.532e-05),
    5: (11.825103, -7.691e-03, -4.9795e-02, 7.88385e-02, -7.0452e-02, 4.5429e-02, -2.1008e-02, 6.3682e-03, -1.1e-03, 8.086e-05),
    6: (1.9017643, -1.3962e-02, -2.4848e-02, 5.11311e-02, -5.3131e-02, 3.74405e-02, -1.793e-02, 5.4545e-03, -9.25e-04, 6.541e-05),
    7: (-41.25, -8.838e-03, -3.904e-03, -1.8169e-02, 2.7863e-02, -2.4883e-02, 1.41866e-02, -4.942e-03, 9.569e-04, -7.8e-05),
    8: (9.1661668, 4.2014e-02, -7.4103e-02, 6.14437e-02, -4.2747e-02, 2.05091e-02, -5.444e-03, 6.358e-04, -1.45e-05, 0.0),
    9: (9.685266, 3.23547e-02, -8.3412e-02, 8.86206e-02, -6.2547e-02, 2.93986e-02, -8.319e-03, 1.2292e-03, -6.95e-05, 0.0),
    10: (-2.087742, -1.375e-03, -4.2277e-02, 4.18318e-02, -2.2311e-02, 7.1729e-03, -1.325e-03, 1.022e-04, 5.121e-06, -9.69e-07),
    11: (-38.01108, 7.47381e-02, -6.2288e-02, 3.26386e-02, -1.2561e-02, 3.2923e-03, -5.71e-04, 6.161e-05, -3.68e-06, 9.266e-08),
    12: (-10.62234, 4.90935e-02, -3.3728e-02, 1.4294e-02, -4.536e-03, 9.896e-04, -1.43e-04, 1.281e-05, -6.43e-07, 1.364e-08),
    13: (-5.925617, 3.9065e-03, -1.7974e-02, 8.8721e-03, -3.371e-03, 8.317e-04, -1.23e-04, 1.068e-05, -4.98e-07, 9.659e-09),
    14: (0.60011, -3.136e-02, 3.2533e-03, -5.02e-04, 2.773e-04, -1.11e-04, 2.059e-05, -1.95e-06, 9.246e-08, -1.74e-09),
    15: (-0.945574, -1.5437e-01, 2.36798e-02, 7.2144e-03, -4.001e-03, 8.322e-04, -9.63e-05, 6.477e-06, -2.37e-07, 3.637e-09),
    16: (-1.372566, -1.42738e-01, 4.49077e-02, -9.058e-03, 1.2208e-03, -1.09e-04, 6.27e-06, -2.21e-07, 4.365e-09, -3.79e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15}  # number: front surface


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
