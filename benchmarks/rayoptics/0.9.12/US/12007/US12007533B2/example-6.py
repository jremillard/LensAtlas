"""US12007533B2/example-6: miniature camera lens, 7 elements, 4.06 mm, f/1.49. RayOptics 0.9.12.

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
EPD = 4.06 / 1.49
HALF_FIELD = 44.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.62, None),  # 1: stop
    (1.9734, 0.721, (1.56, 58.4)),
    (4.9739, 0.2093, None),
    (-10.0707, 0.23, (1.67, 20.4)),
    (-26.0767, 0.0478, None),  # 5
    (6.1788, 0.23, (1.62, 23.5)),
    (5.4862, 0.2085, None),
    (42.3446, 0.6297, (1.55, 56.1)),
    (-5.2326, 0.5936, None),
    (3.2188, 0.3367, (1.67, 20.4)),  # 10
    (2.6005, 0.1794, None),
    (7.2179, 0.4396, (1.55, 56.1)),
    (-4.205, 0.6516, None),
    (-3.5639, 0.23, (1.54, 55.9)),
    (2.7501, 0.17, None),  # 15
    (0.0, 0.21, (1.52, 64.2)),
    (0.0, 0.2427, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.134, -6.0705e-03, 1.2016e-02, -2.5007e-02, 1.5089e-02, 1.7058e-02, -3.7576e-02, 2.7501e-02, -9.3864e-03, 1.2335e-03),
    3: (-1.0, -1.1771e-02, -2.0758e-02, 2.4986e-03, 4.8217e-02, -1.2348e-01, 1.5162e-01, -1.0036e-01, 3.4137e-02, -4.6753e-03),
    4: (-1.0, 3.8224e-03, 9.9911e-03, -1.6545e-01, 4.9905e-01, -7.4241e-01, 6.617e-01, -3.5991e-01, 1.0989e-01, -1.431e-02),
    5: (-99.0, 9.8079e-03, 6.8886e-02, -5.5713e-01, 1.6516e+00, -2.7161e+00, 2.7378e+00, -1.6865e+00, 5.802e-01, -8.4614e-02),
    6: (-99.0, -2.5488e-02, 8.4228e-02, -5.8049e-01, 1.4275e+00, -2.0421e+00, 1.8344e+00, -1.0244e+00, 3.2768e-01, -4.5693e-02),
    7: (8.1026, -7.4299e-02, 3.8241e-02, 5.0211e-02, -4.1008e-01, 9.2571e-01, -1.0828e+00, 7.1771e-01, -2.5405e-01, 3.7416e-02),
    8: (15.2882, -6.6458e-02, 7.5926e-02, -2.7701e-01, 6.094e-01, -8.9971e-01, 8.425e-01, -4.8078e-01, 1.5081e-01, -1.9918e-02),
    9: (2.1893, -5.4147e-02, -1.7878e-02, 8.2942e-02, -1.8585e-01, 2.2744e-01, -1.6959e-01, 7.532e-02, -1.8245e-02, 1.8146e-03),
    10: (-1.0, -8.8607e-02, 5.6103e-02, -8.6538e-02, 9.2785e-02, -5.9788e-02, 2.3024e-02, -5.2384e-03, 6.4994e-04, -3.3833e-05),
    11: (-25.8621, 7.5889e-02, -1.2945e-01, 8.0473e-02, -2.5395e-02, 2.2139e-03, 1.0962e-03, -3.9417e-04, 5.1681e-05, -2.5036e-06),
    12: (2.2049, -1.3312e-03, 4.4722e-02, -7.1683e-02, 4.6147e-02, -1.7025e-02, 3.7014e-03, -4.5874e-04, 2.9558e-05, -7.5418e-07),
    13: (-0.7621, 6.2451e-02, 6.0076e-04, -1.1865e-02, 5.4146e-03, -1.637e-03, 3.5567e-04, -4.8322e-05, 3.5463e-06, -1.0664e-07),
    14: (-0.2705, -8.4223e-02, 3.0612e-02, -4.2507e-03, 7.1606e-04, -1.975e-04, 3.5759e-05, -3.524e-06, 1.7938e-07, -3.7375e-09),
    15: (-0.4581, -1.1711e-01, 4.4947e-02, -1.345e-02, 2.8842e-03, -4.4686e-04, 4.8238e-05, -3.3602e-06, 1.3365e-07, -2.2912e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
