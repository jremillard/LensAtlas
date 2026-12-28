"""US9507127B2/example-21: camera lens, 7 elements, 4.86 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.86 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.0107, 0.9, (1.5891, 61.1)),  # 1
    (3.892, 2.8, None),
    (-32.8917, 3.4999, (1.9037, 31.3)),
    (-11.2358, 0.2498, None),
    (15.2373, 2.229, (1.5316, 55.5)),  # 5
    (-16.4751, 0.2, None),
    (0.0, 0.7499, None),  # 7: stop
    (-6.2629, 1.0, (1.6335, 23.6)),
    (-431.2715, 0.6, None),
    (-102.6868, 3.0, (1.5316, 55.5)),  # 10
    (-6.6037, 0.1072, None),
    (5.9824, 4.0121, (1.5891, 61.1)),
    (-8.4581, 0.88, None),
    (-5.116, 0.8502, (1.6335, 23.6)),
    (0.0, 0.7, None),  # 15
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 2.76234, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    5: (0.2672988, -6.764982e-04, 9.6416835e-06, -1.5034334e-06, -3.6148733e-08, 3.2472497e-09, 1.4028342e-09, 6.9875212e-10, -5.1173661e-11, -2.7739474e-13),
    6: (0.2186121, -8.0092355e-04, -5.8735782e-05, -1.1678e-06, 4.462708e-07, 9.5652273e-08, 8.9804507e-09, -1.6412884e-09, -7.2878212e-11, 9.8847742e-12),
    8: (-0.987148849, 5.5508345e-03, -3.8122718e-04, 7.7695744e-06, 1.3694439e-06, 9.6194622e-08, -2.2187321e-08, -1.0497061e-09, 4.7564489e-10, -4.280558e-11),
    9: (-1.0, 7.0289821e-03, 1.5128722e-04, 3.4177173e-06, 3.1171762e-07, -2.6082829e-08, -8.9759922e-09, 2.1451224e-10, -1.8478447e-11, -8.1016139e-12),
    10: (0.0, 1.4221628e-03, 3.5285424e-04, -1.6804859e-05, -1.3972364e-07, -2.4849003e-08, 9.6555535e-10, -3.9158072e-11, 7.7652402e-11, -2.5034022e-12),
    11: (-1.0034068488, -7.3940192e-04, -3.6352714e-05, -1.6672164e-06, -3.9149578e-08, -2.5404292e-09, -9.6970634e-10, -4.5347606e-11, -1.6956749e-12, 1.3123297e-12),
    14: (-3.1678823, -4.488557e-03, 2.221718e-05, -9.178371e-07, -3.7215715e-07, 5.893302e-08, 1.9727222e-08, -2.6977002e-09, 5.6360004e-11, 4.2317947e-12),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
