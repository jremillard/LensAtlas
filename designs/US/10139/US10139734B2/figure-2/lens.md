# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x, NA 0.45, Zernike surfaces

- lens: US10139734B2/figure-2
- source: US10139734B2
- example: FIG. 2, tables 1 to 3 for FIG. 2
- type: lithography, mirrors
- elements: 6
- surfaces: Zernike, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.45
- wavelength_um: 0.0135
- reading: AI

## Description

Six freeform mirrors that image a mask onto a wafer, four times smaller, with extreme ultraviolet
light. By Carl Zeiss SMT, from the patent "Imaging optical unit and projection exposure apparatus
for projection lithography, having such imaging optical unit". The surfaces are Zernike polynomials
up to fringe number 83. The last mirror has a hole for the light, which lies beside the middle, so
the middle ray itself is not blocked.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- The table goes from the wafer to the mask, against the light, as in the patent.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Surface: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times the Zernike
  terms. The terms are the Zernike fringe set as the patent lists it: not normalized, with the angle
  phi = arctan(y/x) measured from the x axis, so Z3 = r sin(phi), Z4 = 2r² - 1, Z5 = r² cos(2 phi),
  Z8 = (3r³ - 2r) sin(phi) and so on. r is divided by r_norm first.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Each mirror is shifted in y and then turned about x on its own. The next vertex follows along the
  common axis.

## System

- Object at a distance of 746.817508 from surface 1. The object of this table is the wafer.
- Numerical aperture at the object 0.45.
- Fields, object height in mm as (x, y): (0, 0), (13, 0), (0, -1), (0, 1). The field of the wafer is
  26 mm in x and 2 mm in y.
- The middle of the light cone at the wafer is at a right angle to it.
- Stop: not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | Zernike | -815.057307 | 0 | mirror | mirror 6, half diameter 345.5 |
| 3 | coordinate break |  | -675.774825 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | Zernike | -596.791207 | 0 | mirror | mirror 5, half diameter 87.1 |
| 6 | coordinate break |  | 680.981038 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | Zernike | -1956.667423 | 0 | mirror | mirror 4, half diameter 20.1 |
| 9 | coordinate break |  | -691.475802 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | Zernike | 1050.689137 | 0 | mirror | mirror 3, half diameter 109.1 |
| 12 | coordinate break |  | 557.272397 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | Zernike | 523.97455 | 0 | mirror | mirror 2, half diameter 64.7 |
| 15 | coordinate break |  | -524.089625 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | Zernike | 1123.534155 | 0 | mirror | mirror 1, half diameter 214.1 |
| 18 | coordinate break |  | 1655.915452 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity |  |  | image of this table, the mask |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| r_norm | 345.513288 | 87.084161 | 20.085491 | 109.138967 | 64.710555 | 214.099747 |
| order | fringe | fringe | fringe | fringe | fringe | fringe |
| Z1 | 2.036811E-01 | -2.101583E-01 | 9.791675E-01 | -4.753100E-01 | 6.084620E-01 | -1.328328E-01 |
| Z3 | -4.622368E-02 | -4.102648E-01 | 4.106187E-02 | 2.279709E-02 | -9.223826E-02 | -4.974433E-01 |
| Z4 | 1.502672E-01 | 1.536718E-01 | 8.932223E-05 | -3.387677E-02 | 2.096394E-01 | 7.287420E-02 |
| Z5 | 3.302350E-01 | 5.040206E-01 | -8.889011E-05 | 2.318947E-01 | 7.172789E-03 | 4.427369E-01 |
| Z8 | 8.795437E-02 | -1.434357E-01 | -4.062397E-04 | -3.281428E-02 | -6.511851E-02 | -1.651685E-01 |
| Z9 | -3.559607E-02 | -3.392360E-02 | 4.921593E-04 | 2.654508E-04 | -4.745611E-03 | -3.497452E-03 |
| Z11 | 1.004011E-02 | 3.628111E-02 | 1.693453E-04 | -4.183872E-03 | -7.144762E-03 | 6.697639E-03 |
| Z12 | 1.730550E-02 | 1.297749E-02 | -9.794616E-04 | 2.906227E-04 | -3.569628E-03 | -9.266403E-04 |
| Z15 | 4.526505E-03 | -2.323429E-03 | -3.126011E-05 | -1.982810E-04 | 4.877192E-04 | -8.735480E-04 |
| Z16 | -2.917863E-03 | -5.905068E-04 | 1.799711E-04 | 2.655795E-05 | 1.181737E-04 | -7.109215E-05 |
| Z17 | -2.994194E-04 | 9.478602E-04 | 1.001084E-03 | 4.747523E-04 | 2.271353E-03 | -1.439265E-03 |
| Z20 | 6.219079E-05 | 1.157360E-03 | 4.052376E-05 | -6.681817E-05 | -5.005303E-04 | 3.123340E-04 |
| Z21 | 6.536598E-04 | 2.552431E-04 | -3.621016E-04 | -4.103436E-05 | 8.117940E-05 | 1.579492E-05 |
| Z24 | 3.220819E-04 | -8.108927E-05 | 4.005703E-06 | -9.657608E-06 | 7.003652E-05 | -2.502405E-06 |
| Z25 | -1.896372E-04 | -2.111256E-05 | 3.161891E-05 | 8.523002E-07 | 1.649085E-05 | 8.158673E-07 |
| Z27 | 2.680758E-04 | -7.076978E-04 | -6.299177E-05 | 5.052198E-05 | 4.565672E-04 | -2.721424E-04 |
| Z28 | 1.510469E-04 | -9.954929E-05 | 3.686861E-04 | 2.795910E-05 | -2.228120E-04 | -1.188503E-06 |
| Z31 | 2.320984E-05 | 1.438855E-05 | -2.533954E-06 | 6.834100E-06 | 3.831664E-06 | 1.199150E-06 |
| Z32 | 4.652245E-05 | 1.670763E-05 | -6.326679E-05 | -1.370904E-06 | -4.765698E-06 | -2.511811E-06 |
| Z35 | 2.415836E-05 | -3.841364E-06 | -3.217605E-07 | 1.791326E-08 | 6.486622E-06 | 7.332762E-08 |
| Z36 | -1.244025E-05 | 7.117801E-08 | -8.442395E-09 | 1.261726E-07 | 2.170458E-06 | -1.800178E-07 |
| Z37 | 7.879613E-05 | -5.417742E-05 | -3.778169E-04 | -1.462566E-05 | -9.263605E-05 | 3.111337E-05 |
| Z40 | -4.165405E-05 | 8.788441E-06 | -1.820640E-07 | -5.651706E-06 | -3.146613E-05 | 4.259077E-06 |
| Z41 | 8.547584E-06 | -5.659171E-06 | 6.343531E-05 | 9.061966E-07 | -7.285168E-06 | 1.848286E-06 |
| Z44 | 2.234432E-06 | 9.584126E-07 | 2.316297E-07 | -2.553392E-08 | 3.847438E-06 | -2.421499E-07 |
| Z45 | 3.924061E-06 | -1.193827E-07 | 1.235361E-08 | -9.582351E-08 | -1.631403E-06 | 1.752521E-07 |
| Z48 | 2.227496E-06 | 8.729072E-08 | -2.222237E-10 | 7.608607E-09 | 5.313205E-07 | 1.233056E-07 |
| Z49 | -4.201928E-07 | -1.498689E-07 | 1.003075E-10 | -4.132475E-08 | -2.077396E-07 | 3.557007E-08 |
| Z51 | -2.412428E-05 | -1.698821E-05 | 5.866886E-06 | 4.328044E-06 | -5.755093E-06 | -8.305904E-06 |
| Z52 | -7.394132E-06 | 3.230933E-06 | -6.412281E-05 | -5.566292E-07 | 3.485552E-06 | -1.214308E-06 |
| Z55 | -3.600384E-06 | -4.411820E-07 | -1.314337E-07 | 1.472451E-08 | -2.563601E-06 | 8.082309E-08 |
| Z56 | 1.342046E-06 | -1.070350E-07 | -8.665432E-10 | 5.264635E-08 | -9.649445E-07 | 5.944878E-08 |
| Z59 | -6.193205E-07 | 4.532158E-08 | 1.104728E-09 | 2.595852E-09 | -4.773032E-07 | 2.256681E-08 |
| Z60 | 6.485333E-07 | 1.695111E-07 | -1.871342E-10 | -2.540259E-08 | -2.797744E-07 | -5.091072E-08 |
| Z63 | 2.498364E-07 | -5.628983E-08 | -3.559375E-11 | -5.937333E-09 | 8.172148E-08 | -1.186951E-08 |
| Z64 | -4.901480E-08 | -5.245460E-08 | 9.351954E-13 | 1.184856E-08 | 2.688409E-07 | 3.041063E-08 |
| Z65 | -4.724612E-06 | -3.197761E-06 | 6.526168E-05 | 6.044393E-07 | 2.129320E-06 | 2.710271E-06 |
| Z68 | 4.882484E-07 | 0 | 0 | 0 | 0 | 0 |
| Z69 | -5.443848E-07 | 0 | 0 | 0 | 0 | 0 |
| Z72 | -2.551561E-07 | 0 | 0 | 0 | 0 | 0 |
| Z73 | -9.516715E-08 | 0 | 0 | 0 | 0 | 0 |
| Z76 | -1.491079E-07 | 0 | 0 | 0 | 0 | 0 |
| Z77 | 1.646531E-07 | 0 | 0 | 0 | 0 | 0 |
| Z80 | 1.877854E-07 | 0 | 0 | 0 | 0 | 0 |
| Z81 | -1.412473E-07 | 0 | 0 | 0 | 0 | 0 |
| Z83 | 1.771759E-07 | 0 | 0 | 0 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 5.284608 | 0 | 0 | decenter first |
| 3 | 0 | 0 | -5.284608 | 0 | 0 | tilts first |
| 4 | 0 | 125.320915 | 1.128873 | 0 | 0 | decenter first |
| 6 | 0 | -125.320915 | -1.128873 | 0 | 0 | tilts first |
| 7 | 0 | 226.24722 | 2.23933 | 0 | 0 | decenter first |
| 9 | 0 | -226.24722 | -2.23933 | 0 | 0 | tilts first |
| 10 | 0 | 387.793853 | 0.574186 | 0 | 0 | decenter first |
| 12 | 0 | -387.793853 | -0.574186 | 0 | 0 | tilts first |
| 13 | 0 | 507.398054 | 4.987159 | 0 | 0 | decenter first |
| 15 | 0 | -507.398054 | -4.987159 | 0 | 0 | tilts first |
| 16 | 0 | 710.888395 | 7.305113 | 0 | 0 | decenter first |
| 18 | 0 | -710.888395 | -7.305113 | 0 | 0 | tilts first |
| 19 | 0 | 911.110348 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 4 |  | 0.02 | printed | text |
| nao | numerical aperture at the mask |  | 0.1125 |  | 0.001 | printed | calculated from the printed values at the wafer |
| yo | distance in y between the middles of the fields on the wafer and on the mask | middle ray | 911.110348 | mm | 0.01 | printed | table 3 |

## Printed but not compared

- The half diameters of the mirrors: in the remarks. The wavefront and distortion, where the patent
  gives them: see text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 0.069 um (rms) in the middle of the field and within 0.081 um at its edges and corners. At
  the wafer that is 0.017 um and 0.02 um. The magnification comes out as 1/4.000 in x and 1/4.000 in
  y, the middle ray meets the mask 911.110 mm beside the middle of the field on the wafer.
- The patent prints the turns with the other sign: with the printed sign there is no picture, with
  the other sign it is sharp.
- This is a good test of Zernike surfaces with many terms: mirror 6 has them up to number 83. The
  place of the mask is printed too, and the middle ray meets it within 0.001 mm.
- From ZFR68 on the patent prints one number in each line. It belongs to mirror 6, the first column.
- In the list of the Zernike terms in the text, number 60 is misprinted as cos(26 phi). It is cos(2
  phi).
