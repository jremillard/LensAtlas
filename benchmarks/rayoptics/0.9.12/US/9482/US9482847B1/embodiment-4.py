"""US9482847B1/embodiment-4: miniature camera lens, 6 elements, 4.566 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 4.566 / 1.6
HALF_FIELD = 40.008

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1
    (0.0, -0.279, None),  # 2: stop
    (2.698081453, 0.616, (1.565, 58)),
    (36.82124997, 0.375, None),
    (-5.599970494, 0.23, (1.607, 26.6)),  # 5
    (-149.7883556, 0.368, None),
    (5.752465942, 0.464, (1.65, 21.4)),
    (6.387741751, 0.139, None),
    (-23.32994927, 0.976, (1.565, 58)),
    (-11.52618887, 0.314, None),  # 10
    (49.71647639, 1.252, (1.565, 58)),
    (-1.688505823, 0.625, None),
    (-9.822830406, 0.422, (1.583, 30.2)),
    (1.808263704, 0.5, None),
    (0.0, 0.2, (1.517, 64.13)),  # 15
    (0.0, 0.401, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.2680001, 1.316584e-03, 1.654305e-03, -4.406612e-04, 2.852399e-04, 0.0, 0.0),
    4: (-18.48417, 5.502135e-03, 1.030648e-03, -7.0048e-04, 2.565656e-04, 0.0, 0.0),
    5: (-20.8966, 2.826502e-02, -7.995208e-03, -5.262944e-04, 7.33741e-04, 0.0, 0.0),
    6: (-50.0, 2.22572e-02, -7.843901e-03, -2.150821e-04, 1.11202e-04, 0.0, 0.0),
    7: (-0.2534165, -5.675412e-02, -5.032857e-03, -2.681002e-03, -1.30029e-03, 0.0, 0.0),
    8: (-6.878887, -1.78272e-02, -5.140508e-03, -3.918157e-05, 3.014709e-04, 0.0, 0.0),
    9: (50.0, 1.397688e-03, -1.205056e-03, 3.299426e-04, 5.151536e-05, 0.0, 0.0),
    10: (21.69366, -2.694632e-02, -4.86246e-03, -1.368707e-04, 3.369471e-04, 0.0, 0.0),
    11: (17.78288, -3.45446e-02, 4.257124e-03, -4.341389e-03, -1.393984e-04, 3.646512e-04, -3.978753e-05),
    12: (-2.821013, -6.866895e-03, -3.119914e-03, -9.804925e-05, -2.160941e-05, 1.529787e-06, 2.078856e-06),
    13: (3.538467, -3.588595e-02, 4.630364e-03, -5.355993e-05, -5.729928e-05, 3.892946e-06, -1.722633e-07),
    14: (-5.692642, -2.557653e-02, 4.670552e-03, -4.786285e-04, 1.246726e-05, 7.337188e-07, -3.843737e-08),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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
