"""US12372746B2/embodiment-10: wide-angle lens, 5 elements, 3.09 mm, f/2.38. RayOptics 0.9.12.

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
EPD = 3.09 / 2.38
HALF_FIELD = 56.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.048, None),  # 1: stop
    (2.9042, 0.287, (1.639, 55.4)),
    (7.4567, 0.179, None),
    (-116.4338, 0.612, (1.544, 56)),
    (-2.6795, 0.47, None),  # 5
    (-1.245, 0.2, (1.669, 19.5)),
    (-1.7787, -0.22, None),
    (0.0, 0.331, None),
    (-9.0971, 0.536, (1.562, 44.6)),
    (-17.3553, 0.223, None),  # 10
    (1.0349, 0.9, (1.566, 37.4)),
    (0.9551, 0.73, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.178, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-0.88391, -5.70452178e-02, -6.66351394e-02, 4.30075767e-03, -8.92809817e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-84.4913, -7.07895209e-02, -1.04630908e-01, -6.03818613e-02, 9.80507286e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (90.0, -7.1279852e-02, -1.18378449e-01, 1.27813202e-02, -1.18361304e-01, 1.07821668e-02, -1.07959966e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (3.34036, -4.69036627e-02, -1.47209126e-01, 4.18036983e-01, -1.07277391e+00, 1.37747412e+00, -9.31889559e-01, 2.45430047e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-0.914613, -4.64225266e-01, 2.83188709e+00, -1.38366445e+01, 4.11865277e+01, -7.95127556e+01, 1.03273824e+02, -8.99163331e+01, 5.03376556e+01, -1.63265688e+01, 2.32127951e+00, 0.0, 0.0, 0.0, 0.0),
    7: (-2.74879, 3.33079141e-02, 4.65243017e-01, -3.72212928e+00, 9.0464187e+00, -1.1807777e+01, 9.3696257e+00, -4.545142e+00, 1.24516637e+00, -1.47786292e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (26.4821, 6.61426053e-01, -1.28452933e+00, 1.75019399e+00, -1.80467748e+00, 1.27998255e+00, -5.29749181e-01, 5.6802831e-02, 5.81173189e-02, -3.13956815e-02, 6.59955583e-03, -5.28397399e-04, 0.0, 0.0, 0.0),
    10: (70.5201, -2.94528186e-01, 8.37432451e-01, -7.20399444e-01, -1.88676111e-01, 9.05323956e-01, -8.87404817e-01, 4.91193125e-01, -1.74367659e-01, 4.0566862e-02, -6.0006192e-03, 5.12858268e-04, -1.93007737e-05, 0.0, 0.0),
    11: (-4.73426, -2.04309746e-01, 1.25703643e-01, 2.67442827e-02, -1.23442026e-01, 9.52833952e-02, -3.86671236e-02, 9.76738654e-03, -1.62756557e-03, 1.80941361e-04, -1.30454923e-05, 5.56953149e-07, -1.07762366e-08, 0.0, 0.0),
    12: (-1.88081, -2.74820252e-01, 2.45229447e-01, -1.49169165e-01, 6.23465639e-02, -1.84143173e-02, 3.93159751e-03, -6.1481153e-04, 7.07115895e-05, -5.95343925e-06, 3.61367758e-07, -1.53424989e-08, 4.3082677e-10, -7.16023647e-12, 5.3074233e-14),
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
