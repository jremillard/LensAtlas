"""US8670192B2/example-8: camera lens, 5 elements, 4.66 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.66 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-17.7105, 1.196, (1.58913, 61.1)),  # 1
    (3.4595, 1.5072, None),
    (6.2206, 3.4854, (1.804, 46.6)),
    (-6.9826, 0.4027, None),
    (0.0, 1.9496, None),  # 5: stop
    (-2.7201, 0.7, (1.6515, 20.5)),
    (7.2202, 0.15, None),
    (4.2415, 1.6794, (1.53389, 56)),
    (-6.7453, 0.2, None),
    (4.1135, 1.6, (1.53389, 56)),  # 10
    (-17.0571, 4.0, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 0.8564, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, 4.0043442e-03, -2.3526472e-03, -2.5837156e-04, 3.767028e-05, 3.9400951e-05, 6.8376618e-06, -4.6108111e-05, -9.8547046e-06),
    7: (-1.0, -6.5481554e-03, -2.0769373e-03, -6.4260934e-04, -5.3767222e-05, -8.0366851e-06, -1.8259486e-04, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, 4.6355685e-04, 3.338041e-03, 1.9186304e-05, -4.661979e-05, -1.714652e-05, 5.433795e-07, -1.2618301e-05, 8.2552989e-06),
    9: (-6.247, -2.7742716e-03, 1.260309e-03, 8.1429602e-05, 2.731858e-04, 7.0379162e-05, 5.3922487e-05, 0.0, 0.0),
    10: (-1.0, -5.8996603e-03, -9.1067721e-04, -8.0206423e-05, -6.3372135e-06, 4.1950882e-05, 5.1165981e-05, 0.0, 0.0),
    11: (-1.0, 4.447688e-03, 7.0447659e-04, -1.597585e-04, -1.2226354e-04, 2.0706981e-05, 8.2841831e-05, 0.0, 0.0),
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
