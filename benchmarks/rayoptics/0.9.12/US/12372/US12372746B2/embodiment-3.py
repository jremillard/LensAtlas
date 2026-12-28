"""US12372746B2/embodiment-3: wide-angle lens, 5 elements, 2.27 mm, f/2.37. RayOptics 0.9.12.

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
EPD = 2.27 / 2.37
HALF_FIELD = 52.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.033, None),  # 1: stop
    (1.8834, 0.245, (1.545, 56.1)),
    (9.0909, 0.135, None),
    (10.5076, 0.3, (1.569, 71.3)),
    (-3.1457, 0.237, None),  # 5
    (-1.0666, 0.16, (1.669, 19.5)),
    (-1.6794, -0.09, None),
    (0.0, 0.14, None),
    (-4.3306, 0.339, (1.587, 28.3)),
    (-19.8509, 0.16, None),  # 10
    (0.5703, 0.42, (1.562, 44.6)),
    (0.6052, 0.466, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.432, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (1.53131, -2.74400576e-01, -2.54702452e-01, -5.05009526e-01, -1.16357252e+01, 6.59651292e+01, -1.14743864e+02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (12.2394, -3.24529019e-01, -1.31709628e-01, -5.81241037e+00, 3.51994829e+01, -1.02941234e+02, 1.21453368e+02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.71589, -1.41928192e+00, 9.38010679e+00, -6.71068489e+01, 3.3832934e+02, -1.0536862e+03, 2.00574513e+03, -2.1183319e+03, 9.41138642e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-5.46509, 6.19975498e-01, -5.80236834e+00, 3.31046224e+00, 7.62844414e+01, -3.39468087e+02, 7.4237821e+02, -9.29079507e+02, 6.40420685e+02, -1.91118335e+02, 0.0, 0.0, 0.0, 0.0),
    9: (-30.2125, 3.03967522e+00, -1.60670735e+01, 5.87780726e+01, -1.57790959e+02, 2.99754118e+02, -3.83223632e+02, 2.9461896e+02, -7.89457661e+01, -7.91280177e+01, 9.09519472e+01, -3.78078002e+01, 5.99743244e+00, 0.0),
    10: (-10.3575, -1.04010052e+00, 1.07976317e+01, -4.06795689e+01, 9.03972705e+01, -1.34182363e+02, 1.39226783e+02, -1.02536356e+02, 5.34037376e+01, -1.92318746e+01, 4.55480001e+00, -6.38089196e-01, 4.0047366e-02, 0.0),
    11: (-3.42675, -8.10694273e-01, 2.8521249e+00, -7.97080603e+00, 1.56711567e+01, -2.20063343e+01, 2.20011329e+01, -1.55060303e+01, 7.58815502e+00, -2.5111728e+00, 5.3453179e-01, -6.5945485e-02, 3.58019262e-03, 0.0),
    12: (-2.17427, -8.76698008e-01, 2.26514531e+00, -4.60811829e+00, 6.9034383e+00, -7.62713554e+00, 6.21742139e+00, -3.73161691e+00, 1.63789744e+00, -5.18029275e-01, 1.14749687e-01, -1.68793399e-02, 1.48074129e-03, -5.86456798e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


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
