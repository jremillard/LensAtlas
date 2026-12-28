"""US12332410B2/embodiment-10: miniature camera lens, 10 elements, 8.67 mm, f/1.95. RayOptics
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
EPD = 8.67 / 1.95
HALF_FIELD = 42.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.848, None),  # 1: stop
    (3.16, 1.102, (1.545, 56.1)),
    (11.731, 0.05, None),
    (10.684, 0.31, (1.686, 18.4)),
    (6.553, 0.396, None),  # 5
    (9.385, 0.32, (1.686, 18.4)),
    (8.856, 0.292, None),
    (200.0, 0.575, (1.544, 56)),
    (-9.001, 0.08, None),
    (-6.253, 0.39, (1.639, 23.5)),  # 10
    (-11.55, 0.102, None),
    (-18.244, 0.36, (1.66, 20.4)),
    (-24.285, 0.558, None),
    (7.405, 0.459, (1.639, 23.5)),
    (9.633, -0.56, None),  # 15
    (0.0, 1.547, None),
    (6.814, 0.52, (1.587, 28.3)),
    (4.523, 0.063, None),
    (4.201, 0.64, (1.544, 56)),
    (6.999, 0.988, None),  # 20
    (-18.883, 0.7, (1.534, 56)),
    (6.334, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.2821, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (-0.64457, 2.819123e-03, 3.817882e-04, -2.130933e-04, 1.36474e-04, -4.662744e-05, 8.081691e-06, -6.407564e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-47.1563, 2.715819e-04, 2.133853e-03, -8.916343e-04, 7.099017e-05, 4.545934e-05, -1.345477e-05, 1.015459e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-26.4089, 1.265459e-03, 3.232492e-03, -9.407874e-04, 4.062807e-06, 9.650133e-05, -2.247948e-05, 1.663277e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (3.04722, -1.186843e-03, 1.370191e-03, 6.923099e-05, -3.067791e-04, 1.6553e-04, -3.110677e-05, 2.705026e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (2.7351, -1.5243e-02, -7.133553e-04, 1.345456e-03, -8.541747e-04, 3.755188e-04, -7.005391e-05, 4.58647e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-10.1899, -1.030189e-02, -2.408891e-03, 2.332264e-03, -1.085314e-03, 3.609931e-04, -4.609767e-05, 1.189385e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-99.0, -1.539265e-03, -4.898441e-03, 3.103012e-03, -2.017708e-03, 8.753378e-04, -2.528474e-04, 4.64894e-05, -3.809915e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (8.81619, 1.551573e-02, -2.62861e-02, 1.47632e-02, -1.471794e-03, -2.355895e-03, 1.260585e-03, -2.966298e-04, 3.672903e-05, -2.012178e-06, 0.0, 0.0, 0.0, 0.0),
    10: (1.23749, 1.694024e-02, -2.762408e-02, 1.991873e-02, -1.683598e-02, 2.418996e-02, -2.58516e-02, 1.751666e-02, -7.839313e-03, 2.377669e-03, -4.862442e-04, 6.439169e-05, -4.993701e-06, 1.723153e-07),
    11: (5.13478, 6.096617e-03, -2.729561e-04, -1.609688e-02, 2.035947e-02, -1.199527e-02, 3.470962e-03, -1.252041e-04, -2.775681e-04, 1.104016e-04, -2.215125e-05, 2.605787e-06, -1.709687e-07, 4.843052e-09),
    12: (9.22669, -3.937704e-03, 7.299179e-03, -1.911309e-02, 1.730139e-02, -8.662706e-03, 2.550844e-03, -4.331449e-04, 3.905354e-05, -1.444573e-06, 0.0, 0.0, 0.0, 0.0),
    13: (-12.1636, -1.079527e-02, 4.251354e-03, -5.830716e-03, 3.920275e-03, -1.566335e-03, 3.820695e-04, -5.486147e-05, 4.25177e-06, -1.373118e-07, 0.0, 0.0, 0.0, 0.0),
    14: (4.06559, -1.865228e-02, 1.370799e-03, 9.319474e-04, -1.241414e-03, 5.761317e-04, -1.525002e-04, 2.440272e-05, -2.318997e-06, 1.193816e-07, -2.519484e-09, 0.0, 0.0, 0.0),
    15: (3.36909, -1.96115e-02, 2.922795e-03, -1.754558e-06, -4.898896e-04, 2.1709e-04, -4.947741e-05, 6.650712e-06, -5.243616e-07, 2.235767e-08, -3.979012e-10, 0.0, 0.0, 0.0),
    17: (-7.76232, -9.680193e-03, -1.766477e-03, 1.078121e-04, 1.6934e-04, -7.817919e-05, 1.717536e-05, -2.197853e-06, 1.715e-07, -8.040449e-09, 2.083335e-10, -2.296136e-12, 0.0, 0.0),
    18: (-9.46075, -8.833601e-03, -1.098481e-03, 2.048737e-04, 3.669153e-05, -1.827397e-05, 3.184327e-06, -3.158178e-07, 1.927433e-08, -7.16761e-10, 1.492008e-11, -1.333684e-13, 0.0, 0.0),
    19: (-1.18835, -3.33626e-02, 4.334714e-03, -6.214623e-05, -7.007811e-05, 1.057227e-05, -7.489777e-07, 2.905268e-08, -5.365446e-10, -1.626969e-12, 2.86799e-13, -5.318635e-15, 3.394043e-17, 0.0),
    20: (-0.0646991, -2.168639e-02, 8.075437e-04, 9.186098e-04, -2.71712e-04, 4.095312e-05, -4.019847e-06, 2.764225e-07, -1.361049e-08, 4.779344e-10, -1.167633e-11, 1.883303e-13, -1.800243e-15, 7.712786e-18),
    21: (2.05746, -3.109801e-02, 3.847944e-03, 1.556251e-04, -9.092068e-05, 1.185923e-05, -8.950132e-07, 4.506075e-08, -1.586158e-09, 3.94398e-11, -6.817015e-13, 7.810883e-15, -5.338725e-17, 1.647711e-19),
    22: (-0.95766, -2.92582e-02, 5.06681e-03, -6.499392e-04, 6.500245e-05, -5.245767e-06, 3.355451e-07, -1.644168e-08, 5.981465e-10, -1.568954e-11, 2.863764e-13, -3.439853e-15, 2.441149e-17, -7.75355e-20),
}  # fmt: skip

ELEMENTS = {
    1: 2,
    2: 4,
    3: 6,
    4: 8,
    5: 10,
    6: 12,
    7: 14,
    8: 17,
    9: 19,
    10: 21,
}  # number: front surface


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
