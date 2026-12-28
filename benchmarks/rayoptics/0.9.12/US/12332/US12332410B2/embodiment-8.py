"""US12332410B2/embodiment-8: miniature camera lens, 10 elements, 8.72 mm, f/1.95. RayOptics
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
EPD = 8.72 / 1.95
HALF_FIELD = 42.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.8861, None),  # 1: stop
    (3.112, 1.0931, (1.545, 56.1)),
    (11.914, 0.05, None),
    (13.274, 0.3, (1.686, 18.4)),
    (6.875, 0.3866, None),  # 5
    (9.424, 0.3446, (1.74, 16)),
    (9.68, 0.1586, None),
    (0.0, 0.1272, None),
    (-165.889, 0.6271, (1.544, 56)),
    (-9.389, 0.0588, None),  # 10
    (-10.585, 0.3505, (1.66, 20.4)),
    (-17.222, 0.7457, None),
    (8.243, 0.4298, (1.639, 23.5)),
    (8.224, 0.6036, None),
    (-5.537, 0.5536, (1.544, 56)),  # 15
    (-5.685, 0.0798, None),
    (7.339, 0.5273, (1.587, 28.3)),
    (6.414, 0.0734, None),
    (6.317, 0.6814, (1.544, 56)),
    (10.56, 0.4851, None),  # 20
    (-30.522, 0.6563, (1.534, 56)),
    (5.269, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.7755, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-0.6554861, 2.741177e-03, 2.831518e-04, -6.6925e-05, 2.806464e-05, -9.254249e-06, 1.555859e-06, -2.015964e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-47.38527, 8.382871e-04, 2.493107e-03, -1.744085e-03, 5.497855e-04, -9.609622e-05, 8.105182e-06, -2.783898e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-25.06529, 2.506337e-03, 2.909641e-03, -1.225851e-03, 2.564856e-04, 5.335204e-06, -7.499976e-06, 7.180567e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (5.188208, 8.185416e-04, -1.691453e-04, 1.239364e-03, -8.482347e-04, 3.050545e-04, -5.027051e-05, 3.469337e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (4.006498, -1.42355e-02, 3.205859e-05, -2.970477e-05, -3.373005e-05, 1.049892e-04, -2.369982e-05, 1.389713e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-7.142685, -9.127036e-03, -1.167121e-03, 7.855806e-04, -3.420683e-04, 1.775238e-04, -2.668896e-05, 7.995478e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-98.91317, 1.404984e-03, -5.984338e-03, 5.790048e-03, -4.303918e-03, 1.93415e-03, -5.144306e-04, 7.691099e-05, -5.04234e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (4.36344, 8.454286e-03, -8.361889e-03, 2.195422e-03, 1.348491e-03, -1.616526e-03, 7.146935e-04, -1.675335e-04, 2.090496e-05, -1.12439e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-52.26089, -2.96493e-03, -9.447672e-03, 7.530998e-03, -3.859812e-03, 1.33922e-03, -3.109487e-04, 4.87025e-05, -4.618437e-06, 1.877567e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-43.49331, -1.255088e-02, 1.001943e-02, -1.301833e-02, 9.088328e-03, -3.814833e-03, 9.995539e-04, -1.612742e-04, 1.480058e-05, -5.920293e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (2.503949, -1.971354e-02, 2.460926e-03, -1.474061e-03, 4.058394e-04, 6.596709e-06, -6.082107e-05, 2.490018e-05, -5.444939e-06, 7.180788e-07, -5.413802e-08, 1.811097e-09, 0.0, 0.0, 0.0),
    14: (1.641016, -1.857238e-02, 2.933595e-03, -1.923655e-03, 6.765036e-04, -1.381937e-04, 1.467398e-05, -4.382258e-07, -5.089777e-08, 4.6063e-09, -1.071623e-10, 0.0, 0.0, 0.0, 0.0),
    15: (0.4701343, 1.625284e-02, -7.018385e-03, 1.363477e-03, -7.491757e-04, 3.617878e-04, -8.773535e-05, 1.177165e-05, -9.057108e-07, 3.766235e-08, -6.580248e-10, 0.0, 0.0, 0.0, 0.0),
    16: (0.2729482, -1.050354e-03, 5.837379e-03, -5.059857e-03, 1.705656e-03, -3.075668e-04, 3.320277e-05, -2.2036e-06, 8.690136e-08, -1.814976e-09, 1.448961e-11, 0.0, 0.0, 0.0, 0.0),
    17: (-13.61074, -2.424525e-02, 8.177872e-03, -3.456043e-03, 1.108167e-03, -2.793622e-04, 4.943888e-05, -5.755709e-06, 4.289321e-07, -1.967305e-08, 5.056472e-10, -5.57529e-12, 0.0, 0.0, 0.0),
    18: (-12.99327, -1.502938e-02, -4.341781e-04, -1.80571e-04, 7.29923e-04, -3.561114e-04, 8.674323e-05, -1.289654e-05, 1.25801e-06, -8.252751e-08, 3.618693e-09, -1.019237e-10, 1.670154e-12, -1.211901e-14, 0.0),
    19: (-1.174723, -1.063158e-02, -9.545082e-03, 4.383052e-03, -1.096181e-03, 1.918716e-04, -2.463292e-05, 2.306389e-06, -1.548601e-07, 7.311961e-09, -2.359712e-10, 4.945684e-12, -6.061478e-14, 3.296356e-16, 0.0),
    20: (0.5674582, -2.030405e-02, 5.982365e-03, -3.003068e-03, 9.287803e-04, -1.695059e-04, 1.975288e-05, -1.54799e-06, 8.371232e-08, -3.138053e-09, 8.016554e-11, -1.331919e-12, 1.296855e-14, -5.608784e-17, 0.0),
    21: (0.0, -3.94554e-02, 6.950861e-03, -1.662413e-04, -1.07401e-04, 1.88577e-05, -1.673953e-06, 9.503436e-08, -3.697094e-09, 1.007459e-10, -1.915295e-12, 2.469491e-14, -2.027981e-16, 9.295344e-19, -1.693842e-21),
    22: (-0.9985711, -3.636026e-02, 7.636099e-03, -1.083269e-03, 1.064049e-04, -7.625869e-06, 4.155072e-07, -1.764267e-08, 5.832699e-10, -1.459724e-11, 2.632662e-13, -3.186584e-15, 2.297768e-17, -7.430518e-20, 8.362212e-25),
}  # fmt: skip

ELEMENTS = {
    1: 2,
    2: 4,
    3: 6,
    4: 9,
    5: 11,
    6: 13,
    7: 15,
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
