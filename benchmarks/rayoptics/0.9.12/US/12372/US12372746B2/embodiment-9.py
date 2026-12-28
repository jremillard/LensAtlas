"""US12372746B2/embodiment-9: wide-angle lens, 5 elements, 2.13 mm, f/2.3. RayOptics 0.9.12.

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
EPD = 2.13 / 2.3
HALF_FIELD = 56.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.1109, 0.23, (1.544, 56)),  # 1
    (5.5913, 0.025, None),
    (0.0, 0.158, None),  # 3: stop
    (187.569, 0.387, (1.534, 56)),
    (-1.7899, 0.275, None),  # 5
    (-1.047, 0.2, (1.68, 18.2)),
    (-1.7883, -0.171, None),
    (0.0, 0.211, None),
    (369.5993, 0.4, (1.566, 37.4)),
    (-3.755, 0.359, None),  # 10
    (0.7176, 0.448, (1.639, 23.5)),
    (0.5786, 0.54, None),
    (0.0, 0.165, (1.517, 64.2)),
    (0.0, 0.117, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    1: (2.88318, -2.07758803e-01, 3.42437466e-01, -4.2657355e+00, 1.55554885e+01, -3.0972225e+01, 2.45680552e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (13.497, -1.86450099e-01, -6.87720898e-01, 2.29418441e+00, -6.08256268e+00, -2.87315254e+00, 2.90056421e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-90.0, -2.4600222e-01, -9.63744835e-01, 3.85681679e+00, -2.38890994e+01, 5.71000637e+01, -7.12185758e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (4.70721, -2.89454198e-01, -2.08896417e-01, -1.15587634e+00, 5.44306401e+00, -1.08983729e+01, 4.962763e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-0.327632, -5.86821503e-01, -1.85079392e+00, 1.65446084e+01, -9.53305419e+01, 3.95905472e+02, -9.21903245e+02, 1.07728562e+03, -4.92961973e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-0.237231, 1.12076638e+00, -1.12453105e+01, 4.59450019e+01, -1.30045239e+02, 2.70790603e+02, -3.85357232e+02, 3.43722326e+02, -1.71783556e+02, 3.69045496e+01, 0.0, 0.0, 0.0, 0.0),
    9: (-90.0, 1.92117896e+00, -9.44399682e+00, 3.17675279e+01, -7.69305026e+01, 1.32160962e+02, -1.59392578e+02, 1.33091901e+02, -7.49379219e+01, 2.70117458e+01, -5.59852497e+00, 5.04722169e-01, 0.0, 0.0),
    10: (-55.6288, -6.79715614e-01, 5.96643708e+00, -1.7906979e+01, 3.14681873e+01, -3.78541935e+01, 3.44036515e+01, -2.57513012e+01, 1.6543933e+01, -8.76770792e+00, 3.49813224e+00, -9.46781984e-01, 1.51957184e-01, -1.08266317e-02),
    11: (-5.10048, -1.11357565e-03, -6.60943343e-01, 2.33975342e+00, -5.10095964e+00, 7.35390192e+00, -7.30232902e+00, 5.05602929e+00, -2.42804175e+00, 7.89928482e-01, -1.654594e-01, 2.00606657e-02, -1.06646799e-03, 0.0),
    12: (-3.04188, -2.481431e-01, 4.50442838e-01, -6.66192859e-01, 6.79979305e-01, -4.86121229e-01, 2.48223111e-01, -9.14908945e-02, 2.43566267e-02, -4.63463509e-03, 6.14104435e-04, -5.37626777e-05, 2.79108994e-06, -6.49510994e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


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
