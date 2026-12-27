"""US10139590B2/example-5: camera lens, 6 elements, 6.531 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.531 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-17.58259, 1.044, (1.58913, 61.13)),  # 1
    (5.34072, 1.614, None),
    (18.64849, 2.636, (1.755, 52.32)),
    (-131.13431, 2.108, None),
    (0.0, 0.193, None),  # 5: stop
    (9.77581, 3.689, (1.755, 52.32)),
    (-12.51082, 0.22, None),
    (10.63266, 0.857, (1.6335, 23.62)),
    (4.85942, 0.227, None),
    (5.98876, 4.276, (1.53114, 55.43)),  # 10
    (-7.42135, 0.675, None),
    (-6.95358, 2.189, (1.6335, 23.62)),
    (184.22198, 0.5, None),
    (0.0, 0.9, (1.5168, 64.2)),
    (0.0, 2.623, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    8: (-4.0483259, 2.5227811e-18, -2.7312921e-03, -3.8006373e-04, 3.5728748e-04, -1.0320016e-04, -2.7861004e-05, 3.0859328e-05, -6.4324125e-06, -3.782121e-07, 2.7251806e-07, -2.4963264e-08, -3.3485143e-09, 1.0036278e-09, -6.641948e-11),
    9: (-0.18653475, -5.2902413e-17, -1.146344e-03, 5.7271889e-04, -9.1918814e-04, 3.2537773e-04, 8.6846987e-05, -1.2195175e-04, 2.6401541e-05, 6.0229914e-06, -2.0815075e-06, -2.22573e-07, 8.6041333e-08, 2.5664127e-09, -1.2365101e-09),
    10: (0.2315539, 2.5416577e-17, 3.9017128e-03, 9.0350016e-05, -7.734551e-04, 3.8195189e-04, -2.6134373e-05, -7.0312697e-05, 2.0700172e-05, 3.0213406e-06, -1.3765208e-06, -9.3798119e-08, 4.8981765e-08, 8.813243e-10, -6.4337325e-10),
    11: (-0.77866246, 4.8297133e-17, 4.6815446e-03, 3.0059019e-03, -1.9325463e-03, -1.824295e-04, 3.5303533e-04, -1.528023e-05, -3.5053044e-05, 1.0524338e-06, 2.6965101e-06, -9.081777e-08, -9.5996182e-08, 1.6160156e-09, 1.3624089e-09),
    12: (-5.7188471, 1.2897117e-18, 2.7637688e-03, 5.233527e-03, -3.9876551e-03, -2.1688467e-05, 7.089027e-04, -1.4926017e-04, -5.0248865e-05, 1.8748831e-05, 7.8709283e-07, -8.8259189e-07, 5.537717e-08, 1.4711884e-08, -1.7506507e-09),
    13: (-1.43373647, 2.1696298e-16, 1.7570127e-03, 2.4275719e-03, -1.1250364e-03, -9.4730277e-05, -4.753804e-05, 1.2166435e-04, -3.371004e-05, -1.5363466e-06, 1.1068861e-06, 1.2292234e-07, -3.9447209e-08, -1.6287528e-09, 4.7154607e-10),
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
