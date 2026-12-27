"""US9201224B2/embodiment-5: camera lens, 8 elements, 19.7 mm, f/2.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 19.7 / 2.58

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (130.02, 5.0, (1.8348, 42.7)),  # 1: stop
    (0.0, 0.1, None),
    (46.528, 2.67, (1.6188, 63.9)),
    (24.644, 7.86, None),
    (-90.491, 2.0, (1.6477, 33.8)),  # 5
    (20.529, 10.56, None),
    (34.332, 3.0, (1.9229, 20.9)),
    (57.833, 26.59, None),
    (22.343, 5.35, (1.5928, 68.6)),
    (92.54, 0.1, None),  # 10
    (22.343, 5.35, (1.5928, 68.6)),
    (92.54, 6.25, None),
    (-40.887, 1.39, (1.8211, 24.1)),
    (38.392, 2.72, None),
    (80.099, 2.66, (1.6385, 55.4)),  # 15
    (-23.408, 27.41, None),
    (0.0, 1.0, (1.5168, 64.2)),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, -3.0148e-06, -5.9857e-10, -6.9641e-11, 1.9627e-13, -5.279e-16),
    14: (0.0, 6.0332e-05, 0.0, 0.0, 0.0, 0.0),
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
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
opm.update_model()


# RayOptics gives the rear focal length. The image is in glass: divide by its index to get 1 / power.
lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl / 1.5168}
print(json.dumps(out))
