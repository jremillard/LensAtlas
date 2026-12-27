"""US9465202B2/example-3: ten-element 15.46 mm f/2.88 wide-angle lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

D_NM = 587.5618
HALF_FIELD = 42.95

ASPHERES = {  # K, then A3 to A20
    3: (-1.0, 2.3208661e-04, 4.052437e-05, -1.4850516e-05, 6.1217287e-07, 1.2975616e-08, -1.1303789e-09,
        -6.5526765e-11, -2.5470778e-13, 1.4919223e-13, 9.7671945e-15, 2.2050248e-16, -1.4298172e-17,
        -2.0056774e-18, -1.3015281e-19, -4.8979331e-21, 4.1230613e-23, 2.7123602e-23, 3.1611918e-24),
    4: (-1.0, 6.5424628e-04, -1.3653009e-05, -7.1675113e-06, -7.0296219e-07, 2.844401e-08, 2.3450021e-09,
        -2.9623894e-11, -1.1374226e-11, -7.6921193e-13, -2.0771859e-14, 8.1358888e-16, 1.7301302e-16,
        1.4373148e-17, 9.1125714e-19, 4.6402524e-20, 1.8143374e-21, 3.5704141e-23, -2.3804147e-24),
    14: (-1.0, 1.0529056e-03, -5.2257638e-04, -3.4473682e-04, 5.0279297e-04, -2.4284857e-04, 3.8449764e-05,
         9.592936e-06, -4.7788576e-06, 4.4094477e-07, 1.0955305e-07, -2.6889425e-08, 5.1555347e-10,
         4.1805574e-10, -4.3160688e-11, -6.5726414e-13, 3.3491673e-13, -1.8401484e-14, 2.8240955e-16),
    15: (-1.0, 2.0038988e-03, -2.4316313e-03, 1.3262039e-03, -2.6396988e-04, -5.0891205e-05, 2.8162254e-05,
         -8.5213671e-07, -1.1793944e-06, 1.0704065e-07, 3.2734998e-08, -4.4312739e-09, -5.5463237e-10,
         1.0524477e-10, 4.0137518e-12, -1.3923535e-12, 2.3442918e-14, 7.1987538e-15, -3.4821501e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, glass
    (67.368, 1.28, (1.62041, 60.3)),
    (14.272, 2.33, None),
    (9.467, 2.5, (1.6968, 55.5)),
    (6.253, 7.99, None),
    (19.224, 10.32, (1.83481, 42.7)),
    (-24.614, 4.0, (1.84666, 23.8)),
    (-49.334, 3.5, None),
    (0.0, 4.0, None),  # 8, stop
    (-14.173, 0.8, (1.51742, 52.4)),
    (14.108, 2.95, (1.497, 81.5)),
    (-579.192, 0.15, None),
    (26.417, 5.15, (1.59522, 67.7)),
    (-14.112, 0.16, None),
    (-75.656, 2.7, (1.58312, 59.4)),
    (-15.853, 0.15, None),
    (-14.184, 1.05, (1.673, 38.1)),
    (61.544, 4.54, (1.497, 81.5)),
    (-21.894, 15.6, None),
    (0.0, 2.8, (1.5168, 64.2)),
    (0.0, 0.014599, None),
]


def build(rows):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=15.46 / 2.88)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == 8:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius, cc=conic, coefs=[0.0, 0.0, *terms]  # starts with r^1
            )
    opm.update_model()
    return opm


lens = build(ROWS)
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
try:
    ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
    height = abs(float(ray[-1][0][1]))
except TraceError:  # the chief ray is lost
    height = float("nan")
# Cut after surface 18, the last with power: the back focus with the plate taken out.
out = {
    "f": lens["analysis_results"]["parax_data"].fod.efl,
    "bf": build(ROWS[:18])["analysis_results"]["parax_data"].fod.bfl,
    "ih": height,
}
print(json.dumps(out))
