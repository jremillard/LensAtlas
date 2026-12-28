"""US12025777B2/embodiment-6: wide-angle lens, 8 elements, 3.96 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 3.96 / 1.9
HALF_FIELD = 46.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-10.0, 0.695, (1.566, 37.4)),  # 1
    (-11.691, 0.484, None),
    (0.0, -0.184, None),  # 3: stop
    (3.066, 0.498, (1.545, 56.1)),
    (-55.167, 0.035, None),  # 5
    (4.301, 0.25, (1.65, 21.5)),
    (4.273, 0.517, None),
    (-17.413, 0.325, (1.669, 19.5)),
    (6.485, 0.03, None),
    (5.869, 0.731, (1.544, 56)),  # 10
    (-9.612, 0.454, None),
    (-29.894, 0.38, (1.566, 37.4)),
    (10.034, 0.03, None),
    (1.938, 0.533, (1.544, 56)),
    (5.057, 0.717, None),  # 15
    (1.613, 0.435, (1.566, 37.4)),
    (0.983, 0.52, None),
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.132, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (15.124, 8.1271e-04, 2.2051e-03, -3.5247e-04, 1.516e-04, -2.9372e-05, 1.6811e-06, 0.0, 0.0, 0.0),
    2: (-46.96, 6.7163e-03, 1.4085e-03, 2.1932e-03, -5.7004e-04, 6.2621e-05, 5.4418e-05, 0.0, 0.0, 0.0),
    4: (-0.26568, -6.3849e-03, 8.8779e-03, -3.4645e-02, 4.6403e-02, -2.9492e-02, 7.6154e-03, 0.0, 0.0, 0.0),
    5: (-1.0, -9.1298e-02, 1.5019e-01, -2.0072e-01, 1.5883e-01, -6.5483e-02, 8.5093e-03, 1.6406e-03, 0.0, 0.0),
    6: (-24.579, -3.2466e-02, 1.3713e-01, -1.9646e-01, 1.7804e-01, -1.0295e-01, 3.3331e-02, -4.4826e-03, 0.0, 0.0),
    7: (-7.552, -6.3957e-03, 5.2453e-03, 1.9953e-02, -4.6791e-02, 3.5487e-02, -1.4635e-02, 2.5794e-03, 0.0, 0.0),
    8: (50.0, -7.7965e-02, 4.3785e-02, -4.671e-02, 3.661e-02, -1.9137e-02, 3.9796e-03, 0.0, 0.0, 0.0),
    9: (6.2296, -7.8374e-02, 4.6394e-02, -9.3023e-03, -6.1148e-03, 4.3112e-03, -7.2495e-04, 0.0, 0.0, 0.0),
    10: (-22.063, -1.6619e-02, 1.4706e-02, -1.2568e-03, -3.5491e-03, 1.5848e-03, -1.7935e-04, 0.0, 0.0, 0.0),
    11: (-68.987, -9.1639e-03, -3.2882e-03, 2.4554e-03, -7.2098e-03, 5.9019e-03, -2.0514e-03, 2.6859e-04, 0.0, 0.0),
    12: (-44.528, -1.077e-02, 4.4609e-02, -3.7092e-02, 1.5561e-02, -4.2908e-03, 7.0965e-04, -5.5408e-05, 0.0, 0.0),
    13: (-1.0, -1.661e-01, 1.3848e-01, -7.2177e-02, 2.4069e-02, -5.5183e-03, 8.3071e-04, -6.9766e-05, 2.3297e-06, 0.0),
    14: (-5.2432, 1.1295e-02, 8.9772e-04, -1.5427e-02, 7.2741e-03, -1.8937e-03, 3.094e-04, -2.7888e-05, 1.0286e-06, 0.0),
    15: (0.38998, 1.239e-01, -8.6281e-02, 2.6393e-02, -4.9063e-03, 5.7693e-04, -4.1179e-05, 1.5432e-06, -2.0382e-08, 0.0),
    16: (-6.4439, -1.3114e-01, 3.1652e-02, -4.0807e-03, 4.4033e-04, -4.3887e-05, 1.9648e-06, 1.1387e-07, -1.3905e-08, 3.3081e-10),
    17: (-3.2354, -1.0108e-01, 4.5272e-02, -1.4471e-02, 3.2139e-03, -4.8935e-04, 4.9436e-05, -3.1301e-06, 1.1164e-07, -1.7044e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
