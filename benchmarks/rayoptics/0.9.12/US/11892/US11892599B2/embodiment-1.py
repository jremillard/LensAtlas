"""US11892599B2/embodiment-1: miniature camera lens, 9 elements, 9.063 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 9.063 / 1.9
HALF_FIELD = 35.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.969, None),  # 1: stop
    (3.492, 1.194, (1.544, 55.9)),
    (32361.087, 0.013, None),
    (11.025, 0.253, (1.639, 23.5)),
    (4.725, 0.759, None),  # 5
    (18.578, 0.553, (1.544, 55.9)),
    (15.654, 0.271, None),
    (71.85, 0.695, (1.544, 55.9)),
    (-25.42, 0.847, None),
    (-30.954, 0.885, (1.544, 55.9)),  # 10
    (-12.567, 0.796, None),
    (-4.991, 0.233, (1.639, 23.5)),
    (-6.126, 0.02, None),
    (15.723, 0.99, (1.544, 55.9)),
    (-8.056, 0.081, None),  # 15
    (-7.842, 0.689, (1.544, 55.9)),
    (-7.64, 0.369, None),
    (-5.811, 1.01, (1.535, 55.7)),
    (4.864, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),  # 20
    (0.0, 0.513, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.1377, 2.5521e-04, 2.1149e-05, -1.8539e-05, 1.183e-05, -3.1524e-06, 3.5135e-07, -1.4818e-08, -8.988e-11, -8.5384e-13),
    3: (23047000.0, -1.6104e-03, 1.7315e-03, -5.861e-04, 1.4143e-04, -2.2813e-05, 2.1717e-06, -9.2468e-08, 1.0192e-10, -2.2356e-12),
    4: (-6.8304, -8.9649e-03, 3.7339e-03, -8.4896e-04, 1.6048e-04, -1.8872e-05, 1.1859e-06, -3.8896e-08, -2.44e-10, 4.8566e-11),
    5: (-11.114, 6.8699e-03, -7.4279e-05, 3.3387e-04, -8.6254e-05, 1.6843e-05, -5.468e-07, -7.8998e-08, 1.3664e-09, -4.4882e-10),
    6: (-264.54, -1.7721e-03, -1.047e-03, -4.5127e-06, 1.2548e-04, -4.8866e-05, 1.0244e-05, -7.6931e-07, -1.009e-10, 3.6596e-10),
    7: (-122.54, -1.2821e-02, 1.3556e-04, -3.6392e-04, 1.9839e-04, -3.9358e-05, 5.2281e-06, -2.749e-07, 6.7773e-10, -5.24e-11),
    8: (-25.517, -1.6234e-02, 1.0177e-03, -3.9463e-04, 2.216e-04, -4.7054e-05, 4.9431e-06, -1.8968e-07, -1.6521e-09, 2.092e-10),
    9: (-219.1, -1.1143e-02, 1.3832e-03, -3.8802e-04, 1.7803e-04, -4.9826e-05, 6.2252e-06, -2.9667e-07, -3.7305e-10, 1.8254e-11),
    10: (144.98, -1.0831e-02, -1.1223e-04, 4.5176e-05, -5.9056e-05, 1.8577e-05, -3.5641e-06, 2.3411e-07, -1.4894e-09, -4.939e-11),
    11: (-99.534, -1.7171e-02, 1.8049e-03, -5.0989e-04, 1.4811e-04, -3.4463e-05, 5.8149e-06, -6.8247e-07, 4.7255e-08, -1.3645e-09),
    12: (0.7611, -1.8023e-03, 2.5324e-03, -9.6287e-04, 2.3456e-04, -3.0266e-05, 2.0023e-06, -5.7062e-08, 1.0829e-11, 5.6277e-12),
    13: (-3.3661, -5.5975e-03, 8.4818e-04, -9.2296e-05, 1.3819e-05, -4.1441e-08, -1.465e-07, 7.2393e-09, -4.4167e-12, -4.6847e-13),
    14: (-1.3371, -4.4214e-03, -2.3348e-03, 6.7653e-04, -1.3307e-04, 1.929e-05, -2.0217e-06, 1.4e-07, -5.556e-09, 9.439e-11),
    15: (-0.19694, 1.5389e-02, -4.6359e-03, 6.2391e-04, -4.8259e-05, 2.1662e-06, -5.172e-08, 4.9915e-10, -7.8421e-15, 1.6685e-15),
    16: (-2.0184, 1.5732e-02, -4.6558e-03, 6.2407e-04, -4.8243e-05, 2.1669e-06, -5.1687e-08, 5.0035e-10, 2.9756e-14, 2.5633e-15),
    17: (-0.85547, 1.5588e-02, -4.6349e-03, 6.2415e-04, -4.8254e-05, 2.1664e-06, -5.1707e-08, 4.9953e-10, -1.9419e-14, -9.3014e-16),
    18: (-23.074, -1.271e-02, 8.2431e-04, 7.3043e-06, -1.8782e-06, 4.397e-08, 2.1327e-10, -1.2544e-11, 7.4336e-16, -8.6129e-17),
    19: (-8.2136, -9.1746e-03, 1.1971e-03, -9.2433e-05, 4.3949e-06, -1.2734e-07, 2.0803e-09, -1.5063e-11, -6.3827e-16, 2.6796e-16),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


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
